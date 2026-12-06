# Review Loop

How to review and fix one committed ticket until the review is clean, shared by the "auto-implement" and "auto-implement-spec" skills.

Inputs: the ticket and its spec, the absolute path of the worktree holding the ticket's branch, the branch name, and the fixed point every round diffs against. The skill that loads this file names the fixed point; it is chosen so a review sees this ticket's work and nothing older on the branch.

Load the "loop" skill with:

- **Desired outcome**: a review round leaves no finding with a fix verdict.
- **Stop condition**: a finding is escalated, as the "handle-code-review-findings" skill defines it.
- **Round limit**: the `--max-rounds` argument or the limit the user states in words, 1 by default. Each round costs a full review in this session's context, so one review followed by its fixes is the default.

Each round:

1. Load the "code-review" skill in the session that started the loop, since its axis subagents cannot be started from inside another subagent. Give it the fixed point, the worktree path, the branch name, and the ticket and spec. Have every axis subagent start with a fresh context window in that worktree, and carry in each axis brief the findings rejected in earlier rounds with their reasons, so they are reported again only with new evidence.
2. Have the findings handled in the worktree with the "handle-code-review-findings" skill.

Done when the loop has ended and you know why: the desired outcome, an escalated finding, the round limit, or no progress.

The loop ended **clean** when it reached the desired outcome, or when it reached the round limit with every fix-verdict finding of the last round committed. The skills that load this file open a PR only on a clean end.
