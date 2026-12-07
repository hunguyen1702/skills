#!/usr/bin/env python3
"""Runtime for isolated Claude and Codex subscription profiles.

Copy this file and config.json into the same private directory, then invoke it
through the generated per-profile wrappers.  It deliberately never copies,
creates, or logs credentials.
"""
from __future__ import annotations

import argparse
import json
import os
import queue
import re
import subprocess
import sys
import threading
import time
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Iterator, Optional
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

NAME_RE = re.compile(r"^(claude|codex)-[a-z0-9]+(?:-[a-z0-9]+)*$")
DEFAULT_LATENESS_MINUTES = 60
COMMAND_TIMEOUT_SECONDS = 120
LOCK_STALE_SECONDS = COMMAND_TIMEOUT_SECONDS * 4 + 120


class RuntimeErrorMessage(Exception):
    """An expected configuration or runtime error safe to show to users."""


@dataclass(frozen=True)
class Quota:
    state: str  # unknown, active, or inactive
    used_percent: Optional[float] = None
    reset_at: Optional[datetime] = None

    def event_fields(self) -> dict[str, Any]:
        result: dict[str, Any] = {"quota": self.state}
        if self.used_percent is not None:
            result["quota_used_percent"] = self.used_percent
        if self.reset_at is not None:
            result["quota_reset_at"] = self.reset_at.isoformat()
        return result


def now_utc() -> datetime:
    return datetime.now(timezone.utc)


def validate_name(name: str, agent: Optional[str] = None) -> None:
    match = NAME_RE.fullmatch(name)
    if not match:
        raise RuntimeErrorMessage(
            "profile name must match ^(claude|codex)-[a-z0-9]+(?:-[a-z0-9]+)*$"
        )
    if agent is not None and match.group(1) != agent:
        raise RuntimeErrorMessage("profile name prefix must match its agent")


def parse_time(value: Any) -> tuple[int, int]:
    if not isinstance(value, str) or not re.fullmatch(r"(?:[01][0-9]|2[0-3]):[0-5][0-9]", value):
        raise RuntimeErrorMessage("schedule time must use HH:MM")
    return int(value[:2]), int(value[3:])


def load_config(root: Path) -> dict[str, Any]:
    try:
        raw = json.loads((root / "config.json").read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise RuntimeErrorMessage("config.json does not exist under --root") from exc
    except json.JSONDecodeError as exc:
        raise RuntimeErrorMessage("config.json is not valid JSON") from exc
    if not isinstance(raw, dict) or not isinstance(raw.get("profiles"), list):
        raise RuntimeErrorMessage("config.json must contain a profiles list")
    lateness = raw.get("max_lateness_minutes", DEFAULT_LATENESS_MINUTES)
    if not isinstance(lateness, int) or isinstance(lateness, bool) or lateness < 0:
        raise RuntimeErrorMessage("max_lateness_minutes must be a non-negative integer")
    raw["max_lateness_minutes"] = lateness
    seen: set[str] = set()
    for profile in raw["profiles"]:
        if not isinstance(profile, dict):
            raise RuntimeErrorMessage("each profile must be an object")
        name, agent, executable = profile.get("name"), profile.get("agent"), profile.get("executable")
        if not isinstance(name, str) or not isinstance(agent, str):
            raise RuntimeErrorMessage("each profile needs string name and agent")
        if agent not in ("claude", "codex"):
            raise RuntimeErrorMessage("profile agent must be claude or codex")
        validate_name(name, agent)
        if name in seen:
            raise RuntimeErrorMessage("profile names must be unique")
        seen.add(name)
        if not isinstance(executable, str) or not Path(executable).is_absolute():
            raise RuntimeErrorMessage("profile executable must be an absolute path")
        if not isinstance(profile.get("model"), str) or not profile["model"]:
            raise RuntimeErrorMessage("each profile needs a model")
        schedules = profile.get("schedules")
        if not isinstance(schedules, list):
            raise RuntimeErrorMessage("each profile needs a schedules list")
        for schedule in schedules:
            if not isinstance(schedule, dict):
                raise RuntimeErrorMessage("each schedule must be an object")
            parse_time(schedule.get("time"))
            days = schedule.get("days")
            if not isinstance(days, list) or not days or any(
                not isinstance(day, int) or isinstance(day, bool) or day not in range(1, 8)
                for day in days
            ):
                raise RuntimeErrorMessage("schedule days must be a non-empty list of 1 through 7")
        timezone_name = profile.get("timezone")
        if not isinstance(timezone_name, str):
            raise RuntimeErrorMessage("each profile needs a timezone")
        try:
            ZoneInfo(timezone_name)
        except ZoneInfoNotFoundError as exc:
            raise RuntimeErrorMessage("profile timezone is unknown") from exc
    return raw


def find_profile(config: dict[str, Any], name: str) -> dict[str, Any]:
    validate_name(name)
    for profile in config["profiles"]:
        if profile["name"] == name:
            return profile
    raise RuntimeErrorMessage("profile is not configured")


def profile_home(root: Path, profile: dict[str, Any]) -> Path:
    validate_name(profile["name"], profile["agent"])
    home = root / profile["name"]
    if home.is_symlink() or home.resolve().parent != root.resolve():
        raise RuntimeErrorMessage("profile home must be a real directory under the installation root")
    return home


def isolated_env(root: Path, profile: dict[str, Any]) -> dict[str, str]:
    """Return a child environment without parent agent credentials or settings."""
    blocked_exact = {
        "CLAUDE_CODE_OAUTH_TOKEN",
        "CODEX_API_KEY",
        "CODEX_ACCESS_TOKEN",
        "OPENAI_API_KEY",
        "OPENAI_BASE_URL",
    }
    env = {
        key: value
        for key, value in os.environ.items()
        if not (
            key.upper().startswith("ANTHROPIC_")
            or key.upper().startswith("CLAUDE_CODE_USE_")
            or key.upper() in blocked_exact
            or (os.name != "nt" and key == "CLAUDECODE")
        )
    }
    home = profile_home(root, profile)
    home.mkdir(mode=0o700, parents=True, exist_ok=True)
    if profile["agent"] == "claude":
        env["CLAUDE_CONFIG_DIR"] = str(home)
        env.pop("CODEX_HOME", None)
    else:
        env["CODEX_HOME"] = str(home)
        env.pop("CLAUDE_CONFIG_DIR", None)
    return env


def run_capture(command: list[str], env: dict[str, str], cwd: Path, *, input_text: Optional[str] = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        command,
        cwd=str(cwd),
        env=env,
        input=input_text,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=COMMAND_TIMEOUT_SECONDS,
        check=False,
    )


def latest_occurrence(profile: dict[str, Any], now: datetime) -> Optional[datetime]:
    try:
        tz = ZoneInfo(profile["timezone"])
    except ZoneInfoNotFoundError as exc:
        raise RuntimeErrorMessage("profile timezone is unknown") from exc
    local_now = now.astimezone(tz)
    candidates: list[datetime] = []
    for schedule in profile["schedules"]:
        hour, minute = parse_time(schedule["time"])
        for offset in range(8):
            day = local_now.date() - timedelta(days=offset)
            if day.isoweekday() not in schedule["days"]:
                continue
            candidate = datetime(day.year, day.month, day.day, hour, minute, tzinfo=tz)
            if candidate <= local_now:
                candidates.append(candidate.astimezone(timezone.utc))
                break
    return max(candidates) if candidates else None


def parse_reset(value: Any) -> Optional[datetime]:
    try:
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            timestamp = float(value)
            if timestamp > 10_000_000_000:
                timestamp /= 1000
            return datetime.fromtimestamp(timestamp, tz=timezone.utc)
        if isinstance(value, str):
            return datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone(timezone.utc)
    except (OverflowError, OSError, ValueError):
        return None
    return None


def parse_percent(value: Any) -> Optional[float]:
    if isinstance(value, str):
        value = value.strip().rstrip("%")
    try:
        percent = float(value)
    except (TypeError, ValueError):
        return None
    return percent if 0 <= percent <= 100 else None


def quota_from_document(document: Any, now: datetime) -> Quota:
    windows: list[tuple[float, datetime]] = []

    def visit(value: Any) -> None:
        if isinstance(value, dict):
            is_session = value.get("kind") == "session" or value.get("windowDurationMins", value.get("window_minutes")) == 300
            percent = next((value[key] for key in ("usedPercent", "used_percent", "percent", "used_percentage") if key in value), None)
            reset = next((value[key] for key in ("resetsAt", "resetAt", "reset_at", "resets_at") if key in value), None)
            parsed_percent, parsed_reset = parse_percent(percent), parse_reset(reset)
            if is_session and parsed_percent is not None and parsed_reset is not None:
                windows.append((parsed_percent, parsed_reset))
            for child in value.values():
                visit(child)
        elif isinstance(value, list):
            for child in value:
                visit(child)

    visit(document)
    if not windows:
        return Quota("unknown")
    # Codex reports an unstarted window as 0% used with a reset of now + window length.
    active = [(used, reset) for used, reset in windows if reset > now and used > 0]
    if active:
        used, reset = min(active, key=lambda window: window[1])
        return Quota("active", used, reset)
    used, reset = max(windows, key=lambda window: window[1])
    return Quota("inactive", used, reset)


def json_lines(text: str) -> list[Any]:
    values: list[Any] = []
    for line in text.splitlines():
        try:
            values.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    return values


def claude_quota(root: Path, profile: dict[str, Any], now: datetime) -> Quota:
    # Opt in only after confirming this CLI handles /usage without a model turn.
    if not profile.get("claude_usage_verified", False):
        return Quota("unknown")
    env, home = isolated_env(root, profile), profile_home(root, profile)
    try:
        result = run_capture(
            [profile["executable"], "-p", "/usage", "--output-format", "stream-json", "--verbose"], env, home
        )
    except (OSError, subprocess.TimeoutExpired):
        return Quota("unknown")
    # Experimental parser: unsupported or changed output remains unknown.
    if result.returncode != 0:
        return Quota("unknown")
    documents = json_lines(result.stdout)
    return quota_from_document(documents, now)


def codex_quota(root: Path, profile: dict[str, Any], now: datetime) -> Quota:
    env, home = isolated_env(root, profile), profile_home(root, profile)
    messages = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"clientInfo": {"name": "optimize-my-usage", "version": "1"}}},
        {"jsonrpc": "2.0", "method": "initialized", "params": {}},
        {"jsonrpc": "2.0", "id": 2, "method": "account/rateLimits/read", "params": {}},
    ]
    # The app-server answers asynchronously and exits once stdin closes, so stdin
    # stays open until the rate-limit reply arrives.
    try:
        process = subprocess.Popen(
            [profile["executable"], "app-server"], cwd=str(home), env=env, text=True,
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
        )
    except OSError:
        return Quota("unknown")
    replies: queue.Queue[Any] = queue.Queue()

    def read_replies() -> None:
        assert process.stdout is not None
        for line in process.stdout:
            try:
                reply = json.loads(line)
            except json.JSONDecodeError:
                continue
            if isinstance(reply, dict) and reply.get("id") == 2:
                replies.put(reply.get("result"))
                return
        replies.put(None)

    threading.Thread(target=read_replies, daemon=True).start()
    try:
        assert process.stdin is not None
        process.stdin.write("".join(json.dumps(message) + "\n" for message in messages))
        process.stdin.flush()
        result = replies.get(timeout=COMMAND_TIMEOUT_SECONDS)
    except (OSError, queue.Empty):
        result = None
    finally:
        try:
            process.stdin.close()  # type: ignore[union-attr]
        except OSError:
            pass
        process.kill()
        process.wait()
    if result is None:
        return Quota("unknown")
    return quota_from_document(result, now)


def quota_for(root: Path, profile: dict[str, Any], now: datetime) -> Quota:
    if profile["agent"] == "claude":
        return claude_quota(root, profile, now)
    return codex_quota(root, profile, now)


def authenticated(root: Path, profile: dict[str, Any]) -> bool:
    env, home = isolated_env(root, profile), profile_home(root, profile)
    try:
        if profile["agent"] == "claude":
            result = run_capture([profile["executable"], "auth", "status"], env, home)
            if result.returncode != 0:
                return False
            status = json.loads(result.stdout)
            return isinstance(status, dict) and status.get("authMethod") == "claude.ai" and status.get("loggedIn") is not False
        # Codex reports login status, and its isolated credential file must exist.
        result = run_capture([profile["executable"], "login", "status"], env, home)
        summary = (result.stdout + result.stderr).lower()
        return result.returncode == 0 and "chatgpt" in summary and (home / "auth.json").is_file()
    except (OSError, subprocess.TimeoutExpired, json.JSONDecodeError):
        return False


def ensure_codex_instruction(root: Path) -> Path:
    instruction = root / "ok.txt"
    if instruction.exists():
        return instruction
    try:
        with instruction.open("x", encoding="utf-8") as handle:
            handle.write("Reply only with OK.\n")
    except FileExistsError:
        pass
    return instruction


def ping(root: Path, profile: dict[str, Any]) -> int:
    env, home = isolated_env(root, profile), profile_home(root, profile)
    if profile["agent"] == "claude":
        command = [
            profile["executable"], "-p", "OK", "--model", profile["model"], "--system-prompt", "Reply only with OK",
            "--tools", "", "--strict-mcp-config", "--max-turns", "1", "--no-session-persistence",
        ]
    else:
        instruction = ensure_codex_instruction(root)
        command = [
            profile["executable"], "exec", "--ignore-user-config", "--skip-git-repo-check", "--ephemeral",
            "-s", "read-only", "-m", profile["model"], "-c", f"model_instructions_file={json.dumps(str(instruction))}", "Reply only with OK",
        ]
    try:
        result = run_capture(command, env, home)
        return result.returncode
    except (OSError, subprocess.TimeoutExpired):
        return 1


def append_log(root: Path, profile: dict[str, Any], event: dict[str, Any]) -> None:
    log_dir = root / "logs"
    log_dir.mkdir(mode=0o700, parents=True, exist_ok=True)
    record = {"at": now_utc().isoformat(), **event}
    # Never include child stdout or stderr: either may contain credentials.
    with (log_dir / f"{profile['name']}.jsonl").open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, sort_keys=True) + "\n")


def last_event(root: Path, name: str) -> Optional[dict[str, Any]]:
    path = root / "logs" / f"{name}.jsonl"
    try:
        with path.open("r", encoding="utf-8") as handle:
            lines = handle.readlines()
    except FileNotFoundError:
        return None
    for line in reversed(lines):
        try:
            value = json.loads(line)
            if isinstance(value, dict):
                return value
        except json.JSONDecodeError:
            continue
    return None


@contextmanager
def profile_lock(root: Path, profile: dict[str, Any]) -> Iterator[None]:
    lock_dir = root / "locks"
    lock_dir.mkdir(parents=True, exist_ok=True)
    path = lock_dir / f"{profile['name']}.lock"
    for attempt in range(2):
        try:
            descriptor = os.open(str(path), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            break
        except FileExistsError:
            try:
                stale = time.time() - path.stat().st_mtime > LOCK_STALE_SECONDS
            except FileNotFoundError:
                continue
            if attempt == 0 and stale:
                try:
                    path.unlink()
                except FileNotFoundError:
                    pass
                continue
            raise RuntimeErrorMessage("profile trigger is already running")
    else:  # pragma: no cover - defensive, loop either breaks or raises
        raise RuntimeErrorMessage("could not acquire profile trigger lock")
    try:
        os.write(descriptor, str(os.getpid()).encode("ascii"))
        yield
    finally:
        os.close(descriptor)
        try:
            path.unlink()
        except FileNotFoundError:
            pass


def trigger(root: Path, config: dict[str, Any], profile: dict[str, Any], now: Optional[datetime] = None) -> int:
    current = now or now_utc()
    with profile_lock(root, profile):
        occurrence = latest_occurrence(profile, current)
        if occurrence is None:
            append_log(root, profile, {"outcome": "error", "error": "no scheduled occurrence"})
            return 2
        lateness_minutes = (current - occurrence).total_seconds() / 60
        if lateness_minutes > config["max_lateness_minutes"]:
            append_log(root, profile, {"outcome": "skipped-late", "scheduled_at": occurrence.isoformat(), "lateness_minutes": round(lateness_minutes, 1)})
            return 0
        if not authenticated(root, profile):
            append_log(root, profile, {"outcome": "error", "error": "subscription authentication unavailable"})
            return 2
        quota = quota_for(root, profile, current)
        if quota.state == "active":
            append_log(root, profile, {"outcome": "skipped-active-quota", **quota.event_fields()})
            return 0
        code = ping(root, profile)
        if code == 0:
            append_log(root, profile, {"outcome": "pinged", **quota.event_fields()})
            return 0
        append_log(root, profile, {"outcome": "failed", "error": "ping command failed", "exit_code": code, **quota.event_fields()})
        return code if code > 0 else 1


def invoke_profile(root: Path, profile: dict[str, Any], arguments: list[str]) -> int:
    env, home = isolated_env(root, profile), profile_home(root, profile)
    try:
        return subprocess.run([profile["executable"], *arguments], cwd=str(home), env=env, check=False).returncode
    except OSError:
        return 127


def status(root: Path, config: dict[str, Any], name: Optional[str]) -> int:
    profiles = [find_profile(config, name)] if name else config["profiles"]
    payload = []
    for profile in profiles:
        event = last_event(root, profile["name"])
        payload.append({
            "name": profile["name"],
            "agent": profile["agent"],
            "schedules": profile["schedules"],
            "last": event,
            "timezone": profile["timezone"],
            "current": quota_for(root, profile, now_utc()).event_fields() if authenticated(root, profile) else {"quota": "unknown", "auth": "unavailable"},
        })
    print("PROFILE\tTRIGGERS (LOCAL)\tLAST OUTCOME\tQUOTA\tRESET")
    for item in payload:
        schedule = "; ".join(f"{entry['time']} days={','.join(map(str, entry['days']))}" for entry in item["schedules"])
        last = item["last"] or {}
        current = item["current"]
        used = current.get("quota_used_percent", "unknown")
        reset = current.get("quota_reset_at", "unknown")
        print(f"{item['name']}\t{schedule} {item['timezone']}\t{last.get('outcome', 'never')} {last.get('at', '')}\t{used}\t{reset}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True, help="directory containing config.json and this runtime")
    commands = parser.add_subparsers(dest="command", required=True)
    profile = commands.add_parser("profile")
    profile.add_argument("name")
    profile.add_argument("arguments", nargs=argparse.REMAINDER)
    scheduled = commands.add_parser("trigger")
    scheduled.add_argument("name")
    state = commands.add_parser("status")
    state.add_argument("name", nargs="?")
    return parser


def main(argv: Optional[list[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    root = Path(args.root).expanduser().resolve()
    try:
        config = load_config(root)
        if args.command == "profile":
            return invoke_profile(root, find_profile(config, args.name), args.arguments)
        if args.command == "trigger":
            return trigger(root, config, find_profile(config, args.name))
        return status(root, config, args.name)
    except RuntimeErrorMessage as exc:
        print(f"optimize-my-usage: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
