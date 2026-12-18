#!/usr/bin/env python3
"""Fixed-structure part of the setup-the-broken-skills skill, and the session hook that reads it.

Commands:
  init --mode normal|stealth --tracker github|gitlab|local|other [--force]
      Run from inside the repo. Creates .the-broken-skills/ with the config docs, copies the
      tracker template (local also creates issues/, other writes a skeleton for the agent to
      fill), and in stealth mode adds /.the-broken-skills/ to the repo's exclude file (the
      shared one, so worktrees are covered); normal mode removes that entry. Existing docs are
      kept unless --force. Prints what it wrote and kept.
  hook
      SessionStart hook (Claude Code, Codex): reads JSON with "cwd" on stdin and prints one line
      per config doc present: its first "#" heading and its path. Prints nothing when the repo
      has no config, and never fails. extensions/the-broken-skills.ts runs this same command
      on Pi, so both agents get the same text.
"""

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

FOLDER = ".the-broken-skills"
EXCLUDE_ENTRY = f"/{FOLDER}/"
SKILL_DIR = Path(__file__).resolve().parent.parent
TRACKERS = ("github", "gitlab", "local", "other")
# Order of the lines the hook prints.
DOCS = ("issue-tracker.md", "triage-labels.md", "domain.md")

OTHER_SKELETON = """# Issue tracker: <name>

<One paragraph: where issues and specs for this repo live, and the tool used to reach them.>

## Conventions

<How to create, read, list, comment on, label, and close an issue.>

## When a skill says "publish to the issue tracker"

<What to do.>

## When a skill says "fetch the relevant ticket"

<What to do.>

## Planning operations

<How the "shape", "checkpoint", "roadmap-breakdown", and "spec-design" skills create checkpoints, blockers, phases, sub-issues, and blocking edges.>
"""


def repo_root(start):
    path = Path(start).resolve()
    for p in (path, *path.parents):
        if (p / ".git").exists():
            return p
    return None


def git(root, *args):
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, check=True).stdout.strip()


def exclude_file(root):
    # --git-path resolves info/exclude to the common git dir, which every worktree shares.
    path = Path(git(root, "rev-parse", "--git-path", "info/exclude"))
    return path if path.is_absolute() else root / path


def set_excluded(root, excluded):
    path = exclude_file(root)
    lines = path.read_text().splitlines() if path.exists() else []
    has = EXCLUDE_ENTRY in (l.strip() for l in lines)
    if excluded and not has:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("\n".join([*lines, EXCLUDE_ENTRY]) + "\n")
        return f"added {EXCLUDE_ENTRY} to {path}"
    if not excluded and has:
        kept = [l for l in lines if l.strip() != EXCLUDE_ENTRY]
        path.write_text("\n".join(kept) + "\n" if kept else "")
        return f"removed {EXCLUDE_ENTRY} from {path}"
    return f"{path} already {'has' if excluded else 'lacks'} {EXCLUDE_ENTRY}"


def tracker_text(tracker):
    if tracker == "other":
        return OTHER_SKELETON
    return (SKILL_DIR / f"issue-tracker-{tracker}.md").read_text()


def init(root, mode, tracker, force):
    folder = root / FOLDER
    folder.mkdir(exist_ok=True)
    report = []
    docs = {
        "issue-tracker.md": lambda: tracker_text(tracker),
        "triage-labels.md": lambda: (SKILL_DIR / "triage-labels.md").read_text(),
        "domain.md": lambda: (SKILL_DIR / "domain.md").read_text(),
    }
    for name, text in docs.items():
        path = folder / name
        if path.exists() and not force:
            report.append(f"kept {path.relative_to(root)} (exists; pass --force to overwrite)")
        else:
            path.write_text(text())
            report.append(f"wrote {path.relative_to(root)}")
    if tracker == "local":
        (folder / "issues").mkdir(exist_ok=True)
        report.append(f"created {FOLDER}/issues/")
    report.append(set_excluded(root, mode == "stealth"))
    return "\n".join(report)


def heading(path):
    for line in path.read_text().splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return path.stem


def block(root):
    if root is None:
        return ""
    lines = [
        f"- {heading(root / FOLDER / name)}. See `{FOLDER}/{name}`."
        for name in DOCS
        if (root / FOLDER / name).is_file()
    ]
    if not lines:
        return ""
    head = "the-broken-skills config for this repo (issue tracker, triage labels, domain docs). Read a doc in full when a skill needs it:"
    return "\n".join([head, *lines])


def hook(stdin):
    try:
        cwd = json.loads(stdin).get("cwd") if stdin.strip() else None
    except json.JSONDecodeError:
        cwd = None
    return block(repo_root(cwd or os.getcwd()))


def main(argv=None, stdin=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("init")
    p.add_argument("--mode", required=True, choices=("normal", "stealth"))
    p.add_argument("--tracker", required=True, choices=TRACKERS)
    p.add_argument("--force", action="store_true", help="overwrite config docs that already exist")
    sub.add_parser("hook")
    args = parser.parse_args(argv)

    if args.cmd == "hook":
        try:
            out = hook(sys.stdin.read() if stdin is None else stdin)
        except Exception:  # a broken hook must never block the session
            out = ""
        if out:
            print(out)
        return 0

    root = repo_root(os.getcwd())
    if root is None:
        raise SystemExit("not inside a git repo")
    print(init(root, args.mode, args.tracker, args.force))
    return 0


if __name__ == "__main__":
    sys.exit(main())
