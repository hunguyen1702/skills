# Codex session logs

## Finding the repo's sessions

Sessions live in `~/.codex/sessions/YYYY/MM/DD/rollout-<start time>-<id>.jsonl`, so the path already sorts them by start date. The first line is `session_meta`; its `payload.cwd` is the working directory and `payload.id` the session ID. Match `cwd` against the repo root and its worktrees.

Resuming a session appends to the same file, so an old file can hold new entries: check the last line's `timestamp`, not the folder date. A fork is a new file whose `session_meta` names `forked_from_id`. Archived sessions in `~/.codex/archived_sessions/*.jsonl.zst` are compressed; read them only when `zstd` is installed.

## Entries

- Every line is `{timestamp, type, payload}` with an ISO `timestamp`.
- User and assistant messages: `response_item` lines whose `payload.type` is `message`, with `role` `user` or `assistant`. A user message containing `$retro` marks a session that invoked retro.
- Tool calls: `response_item` with `payload.type` `function_call`, `custom_tool_call`, or `local_shell_call`, matched by `call_id` to a `function_call_output` or `custom_tool_call_output`. Codex does not store a success flag; a failure shows only in the output text, such as a non-zero exit code or an error message.
- Turns: `event_msg` lines with `task_started`, `task_complete` (which can carry `error`), and `turn_aborted`.
- Approval requests are not written to the log. Only the policy in force survives, in `turn_context` (`approval_policy`, `sandbox_policy`), so the Permission friction category has no evidence from Codex sessions beyond the user's own messages.
- `compacted` lines mark where the context was compacted.
