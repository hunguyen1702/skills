# Pi session logs

This reference comes from Pi's docs and source, not from real logs. On the first Pi session you read, confirm the keys below against the file, and tell the user about any that differ so this reference can be fixed.

## Finding the repo's sessions

Sessions live in `~/.pi/agent/sessions/--<cwd>--/<timestamp>_<session-id>.jsonl`, where `<cwd>` is the working directory with `/`, `\`, and `:` replaced by `-`. The user can move them with `--session-dir`, `PI_CODING_AGENT_SESSION_DIR`, or the `sessionDir` setting; when the default folder is missing, ask the user where Pi keeps sessions. The first line is a header `{"type":"session","id","timestamp","cwd","parentSession"?}`; match its `cwd` against the repo root and its worktrees.

Resuming a session appends to the same file. `/fork` and `/clone` start a new file whose header names `parentSession`.

## Entries

- Each entry has `type`, `id`, `parentId`, and an ISO `timestamp`. Entries form a tree: branches the user took live in the same file, linked by `parentId`.
- Messages are `message` entries. A user message containing `/skill:retro` marks a session that invoked retro.
- Tool calls: `toolCall` blocks in an assistant message. The result is a separate message with `role: "toolResult"`, `toolCallId`, `toolName`, and `isError`.
- An assistant message with `stopReason` `error` or `aborted`, often with `errorMessage`, marks a failed or interrupted turn.
- `compaction` entries mark where the context was compacted.
