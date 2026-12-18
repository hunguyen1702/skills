#!/usr/bin/env python3
"""Self-check for setup.py. Run: python3 skills/engineering/setup-the-broken-skills/scripts/test_setup.py"""

import json
import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / "setup.py"


def run(cwd, *args, stdin=""):
    return subprocess.run([sys.executable, str(SCRIPT), *args], cwd=cwd, input=stdin, capture_output=True, text=True, check=True).stdout


def hook(cwd):
    return run(cwd, "hook", stdin=json.dumps({"session_id": "s1", "cwd": str(cwd)}))


def git(root, *args):
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, check=True).stdout


def new_repo(base, name):
    root = base / name
    git(base, "init", "-q", str(root))
    (root / "CLAUDE.md").write_text("# rules\n")
    (root / "AGENTS.md").write_text("# rules\n")
    git(root, "add", ".")
    git(root, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "init")
    return root


def porcelain(root):
    return git(root, "status", "--porcelain", "--untracked-files=all")


with tempfile.TemporaryDirectory() as tmp:
    base = Path(tmp).resolve()

    # not set up: the hook prints nothing, also outside any repo and on bad input
    root = new_repo(base, "stealth")
    assert hook(root) == ""
    assert hook(base) == ""
    assert run(root, "hook", stdin="not json") == ""

    # stealth: git sees nothing, the exclude file has the entry, instruction files untouched
    run(root, "init", "--mode", "stealth", "--tracker", "github")
    assert porcelain(root) == "", porcelain(root)
    assert "/.the-broken-skills/\n" in (root / ".git" / "info" / "exclude").read_text()
    assert (root / "CLAUDE.md").read_text() == "# rules\n" and (root / "AGENTS.md").read_text() == "# rules\n"

    # the hook prints one line per doc: its heading and its path, from any subfolder
    (root / "sub").mkdir()
    lines = hook(root / "sub").strip().splitlines()
    assert lines[1:] == [
        "- Issue tracker: GitHub. See `.the-broken-skills/issue-tracker.md`.",
        "- Triage Labels. See `.the-broken-skills/triage-labels.md`.",
        "- Domain Docs. See `.the-broken-skills/domain.md`.",
    ], lines

    # rerun keeps edited docs unless --force; the entry is not duplicated
    (root / ".the-broken-skills" / "triage-labels.md").write_text("# Triage Labels\nmine\n")
    out = run(root, "init", "--mode", "stealth", "--tracker", "gitlab")
    assert "kept .the-broken-skills/triage-labels.md" in out, out
    assert (root / ".the-broken-skills" / "triage-labels.md").read_text() == "# Triage Labels\nmine\n"
    assert (root / ".git" / "info" / "exclude").read_text().count("/.the-broken-skills/") == 1
    run(root, "init", "--mode", "stealth", "--tracker", "gitlab", "--force")
    assert "Issue tracker: GitLab" in hook(root)

    # stealth inside a worktree: the shared exclude file hides the folder there too
    git(root, "worktree", "add", "-q", str(base / "wt"))
    wt = base / "wt"
    run(wt, "init", "--mode", "stealth", "--tracker", "github")
    assert porcelain(wt) == "", porcelain(wt)

    # switching to normal removes the entry, so git sees the docs again
    run(root, "init", "--mode", "normal", "--tracker", "gitlab")
    assert "/.the-broken-skills/" not in (root / ".git" / "info" / "exclude").read_text()
    assert ".the-broken-skills/domain.md" in porcelain(root)

    # normal: only files inside the folder show up, never the journal log
    root = new_repo(base, "normal")
    run(root, "init", "--mode", "normal", "--tracker", "local")
    assert (root / ".the-broken-skills" / "issues").is_dir()
    log_dir = root / ".the-broken-skills" / "journal-log"
    log_dir.mkdir()
    (log_dir / ".gitignore").write_text("*\n")
    (log_dir / "2026-01-01-x.md").write_text("# log\n")
    shown = sorted(l[3:] for l in porcelain(root).splitlines())
    assert shown == [
        ".the-broken-skills/domain.md",
        ".the-broken-skills/issue-tracker.md",
        ".the-broken-skills/triage-labels.md",
    ], shown
    assert "Issue tracker: Local Markdown" in hook(root)

    # other: a skeleton with placeholders for the agent to fill
    root = new_repo(base, "other")
    run(root, "init", "--mode", "stealth", "--tracker", "other")
    assert "<name>" in (root / ".the-broken-skills" / "issue-tracker.md").read_text()

    # a config folder without docs (journal only) prints nothing
    root = new_repo(base, "journal-only")
    (root / ".the-broken-skills" / "journal-log").mkdir(parents=True)
    assert hook(root) == ""

print("ok")
