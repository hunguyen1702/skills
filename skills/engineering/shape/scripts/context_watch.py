#!/usr/bin/env python3
"""Warn the user when a planning session's context grows past the size where planning stays sharp.

Commands:
  on     mark this session as planning (the session id comes from the agent's environment)
  hook   UserPromptSubmit hook (Claude Code, Codex): reads JSON on stdin; when the session is
         marked and its context is past LIMIT, prints a warning shown to the user

Marked sessions live in ~/.cache/hungnguyen-skills/context-watch.json:
  {"sessions": {"<session id>": <unix time marked>}}
extensions/context-watch.ts reads the same file for Pi and holds the same LIMIT and MESSAGE;
keep the two in step.
"""

import json
import os
import sys
import time
from pathlib import Path

LIMIT = 250_000
MESSAGE = "Planning context is at {tokens}K tokens, past the 250K where planning stays sharp: consider a handoff to a new session."
STATE = Path.home() / ".cache" / "hungnguyen-skills" / "context-watch.json"
KEEP_SECONDS = 30 * 24 * 3600
TAIL_BYTES = 4 * 1024 * 1024

# Each agent exposes its session id to the shell commands the model runs.
SESSION_ENV = ("CLAUDE_CODE_SESSION_ID", "CODEX_SESSION_ID", "PI_SESSION_ID")


def load():
    try:
        data = json.loads(STATE.read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        data = {}
    data.setdefault("sessions", {})
    return data


def cmd_on():
    session = next((os.environ[n] for n in SESSION_ENV if os.environ.get(n)), None)
    if not session:
        raise SystemExit(f"no session id: none of {', '.join(SESSION_ENV)} is set")
    data = load()
    now = time.time()
    data["sessions"] = {k: v for k, v in data["sessions"].items() if now - v < KEEP_SECONDS}
    data["sessions"][session] = now
    STATE.parent.mkdir(parents=True, exist_ok=True)
    tmp = STATE.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=2) + "\n")
    os.replace(tmp, STATE)
    print("context watch on")


def tokens_of(record):
    """Context size a transcript line reports, or None when the line reports none."""
    kind = record.get("type")
    # Claude Code: compaction resets the context to compactMetadata.postTokens.
    if kind == "system" and record.get("subtype") == "compact_boundary":
        return (record.get("compactMetadata") or {}).get("postTokens")
    # Claude Code: input_tokens excludes cached tokens, so add the cache fields.
    if kind == "assistant" and not record.get("isSidechain"):
        message = record.get("message") or {}
        usage = message.get("usage") or {}
        total = sum(usage.get(k) or 0 for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))
        return total if total and message.get("model") != "<synthetic>" else None
    # Codex: input_tokens already includes cached tokens; after compaction only total_tokens is set.
    payload = record.get("payload") or {}
    if kind == "event_msg" and payload.get("type") == "token_count" and payload.get("info"):
        usage = payload["info"].get("last_token_usage") or {}
        return max(usage.get("input_tokens") or 0, usage.get("total_tokens") or 0) or None
    return None


def last_tokens(lines):
    for line in reversed(lines):
        try:
            tokens = tokens_of(json.loads(line))
        except (json.JSONDecodeError, AttributeError):
            continue
        if tokens is not None:
            return tokens
    return None


def context_tokens(transcript):
    """Read the newest context size from the transcript's tail, then from the whole file."""
    with open(transcript, "rb") as f:
        size = f.seek(0, os.SEEK_END)
        f.seek(max(0, size - TAIL_BYTES))
        tail = f.read().decode("utf-8", "replace").splitlines()
    tokens = last_tokens(tail[1:] if size > TAIL_BYTES else tail)
    if tokens is None and size > TAIL_BYTES:
        with open(transcript, encoding="utf-8", errors="replace") as f:
            tokens = last_tokens(f.read().splitlines())
    return tokens


def hook(stdin):
    event = json.loads(stdin)
    session, transcript = event.get("session_id"), event.get("transcript_path")
    if not session or not transcript or session not in load()["sessions"]:
        return ""
    tokens = context_tokens(transcript)
    if not tokens or tokens <= LIMIT:
        return ""
    return json.dumps({"systemMessage": MESSAGE.format(tokens=tokens // 1000)})


def main(argv=None, stdin=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv == ["on"]:
        cmd_on()
        return 0
    if argv == ["hook"]:
        try:
            out = hook(sys.stdin.read() if stdin is None else stdin)
        except Exception:  # a broken hook must never block the user's prompt
            out = ""
        if out:
            print(out)
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
