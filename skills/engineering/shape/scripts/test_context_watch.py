#!/usr/bin/env python3
"""Self-check for context_watch.py. Run: python3 skills/engineering/shape/scripts/test_context_watch.py"""

import contextlib
import io
import json
import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import context_watch as cw  # noqa: E402

tmp = Path(tempfile.mkdtemp())
cw.STATE = tmp / "state.json"


def run(*argv, stdin=None, session="s1"):
    for name in cw.SESSION_ENV:
        os.environ.pop(name, None)
    if session:
        os.environ["CLAUDE_CODE_SESSION_ID"] = session
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = cw.main(list(argv), stdin=stdin)
    return code, out.getvalue().strip()


def transcript(name, *records):
    path = tmp / name
    path.write_text("\n".join(json.dumps(r) for r in records) + "\n")
    return str(path)


def claude(input_tokens, cache_read=0, model="claude"):
    usage = {"input_tokens": input_tokens, "cache_creation_input_tokens": 0, "cache_read_input_tokens": cache_read}
    return {"type": "assistant", "message": {"model": model, "usage": usage}}


def codex(input_tokens, total_tokens):
    usage = {"input_tokens": input_tokens, "cached_input_tokens": 0, "total_tokens": total_tokens}
    return {"type": "event_msg", "payload": {"type": "token_count", "info": {"last_token_usage": usage}}}


def hook(path, session="s1"):
    return run("hook", stdin=json.dumps({"session_id": session, "transcript_path": path}))[1]


big = transcript("big.jsonl", {"type": "user"}, claude(2, cache_read=260_000), {"type": "user"})
small = transcript("small.jsonl", claude(2, cache_read=100_000))

# An unmarked session gets nothing, even past the limit.
assert hook(big) == ""

assert run("on") == (0, "context watch on")
assert "s1" in json.loads(cw.STATE.read_text())["sessions"]

# Past the limit: one warning for the user, with the size in K.
out = json.loads(hook(big))
assert "260K" in out["systemMessage"] and "handoff" in out["systemMessage"], out
assert hook(small) == ""
assert hook(big, session="other") == ""

# Synthetic lines carry zero usage and are skipped.
assert hook(transcript("synthetic.jsonl", claude(2, cache_read=260_000), claude(0, model="<synthetic>"))) != ""

# A compaction newer than the last answer resets the size.
compact = {"type": "system", "subtype": "compact_boundary", "compactMetadata": {"postTokens": 15_000}}
assert hook(transcript("compact.jsonl", claude(2, cache_read=300_000), compact)) == ""

# Codex: input_tokens already counts cached tokens; after compaction only total_tokens is set.
assert hook(transcript("codex.jsonl", codex(260_000, 261_000))) != ""
assert hook(transcript("codex-compact.jsonl", codex(260_000, 261_000), codex(0, 20_000))) == ""

# The size is found even when the newest usage line sits before the tail window.
cw.TAIL_BYTES = 64
assert hook(transcript("long.jsonl", claude(2, cache_read=260_000), *[{"type": "user", "pad": "x" * 100}] * 3)) != ""

# Broken input never blocks the prompt.
assert run("hook", stdin="not json") == (0, "")
assert hook(str(tmp / "missing.jsonl")) == ""
try:
    run("on", session=None)
    raise AssertionError("on without a session id must fail")
except SystemExit:
    pass

print("ok")
