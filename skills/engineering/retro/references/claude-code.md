# Claude Code session logs

## Finding the repo's sessions

Sessions live in `~/.claude/projects/<folder>/<session-id>.jsonl`. The folder name is the session's working directory with every character other than a letter or digit replaced by `-`, so `/Users/me/api` becomes `-Users-me-api`, and a worktree at `/Users/me/api/.claude/worktrees/fix` becomes `-Users-me-api--claude-worktrees-fix`. The encoding is lossy (`a-b` and `a/b` collide), so confirm a candidate folder by the `cwd` field on its `user` lines; a `relocated` line carries `relocatedCwd` when the directory changed. List the repo's worktrees with git to catch the ones outside `.claude/worktrees/`.

Skip set-aside files: `<id>.orphaned-*.jsonl` and `<id>.jsonl.superseded-*`.

## Entries

- One JSON object per line. Only some types carry an ISO `timestamp`: `user`, `assistant`, `system`, `attachment`, and a few others. Lines such as `mode`, `permission-mode`, `ai-title`, and `last-prompt` have none, so take the session's time range from the lines that do.
- Resuming a session appends to the same file. A `continued-in` line points to the session that `/clear` started, which has its own file.
- User prompts: `user` lines whose `message.content` is text. A slash command shows as `<command-name>/…</command-name>` in that text, which is how to spot a session that invoked retro (the name ends in `retro`).
- Tool calls: `tool_use` blocks in `assistant` lines. Their results come back as `tool_result` blocks inside the next `user` line, with `is_error: true` on failure.
- Permission denials are also `tool_result` blocks with `is_error: true`; only the text tells them apart, with phrases such as "doesn't want to proceed" or "rejected".
- `system` lines with subtype `compact_boundary` mark where the context was compacted.

## Subagents

Each subagent writes its own transcript to `<session-id>/subagents/agent-<id>.jsonl`, in the same format, with a matching `.meta.json` holding its type and description. Large tool outputs spill into `<session-id>/tool-results/`. Open these only when the main session shows that subagent failing or returning a wrong result.
