# Review Loop

How to review and fix one committed ticket in rounds, shared by the "auto-implement" and "auto-implement-spec" skills.

Inputs: the ticket and its spec, the absolute path of the worktree holding the ticket's branch, the branch name, and the fixed point every round diffs against. The skill that loads this file names the fixed point; it is chosen so a review sees this ticket's work and nothing older on the branch.

Load the "loop" skill with:

- **Desired outcome**: a review round leaves no finding with a fix verdict.
- **Stop condition**: a finding is escalated, as the "handle-code-review-findings" skill defines it.
- **Round limit**: the `--max-rounds` argument or the limit the user states in words, 1 by default. Each round costs a full review in this session's context, so one review followed by its fixes is the default.

Each round:

1. Load the "code-review" skill in the session that started the loop, since its axis subagents cannot be started from inside another subagent. Give it the fixed point, the worktree path, the branch name, and the ticket and spec. Have every axis subagent start with a fresh context window in that worktree, and carry in each axis brief the findings rejected in earlier rounds with their reasons, so they are reported again only with new evidence.
2. Record the branch tip, then have the findings handled in the worktree with the "handle-code-review-findings" skill.

Done when the loop has ended and you know why: the desired outcome, an escalated finding, the round limit, or no progress.

## Check the last round's fixes

When the loop ends on the round limit or on no progress with fixes committed in its last round, no review has read those fixes. Check them: start a subagent with a fresh context window in the worktree, and give it the diff from the tip recorded in that round to the branch tip, the fix-verdict findings of that round, and the ticket and spec. Have it report each fix that does not resolve its finding, breaks code around it, or changes anything no finding asked for. When you cannot start subagents, run the check yourself, reading only that diff and those findings.

Done when every fix of the last round is judged.

## How the loop ended

The loop ended **blocked** only on an escalated finding, since only the user can make that call. Every other end lets the skill that loaded this file carry on to its PR, so the user is never waiting on work the agent can judge alone.

Done when you hold the **open findings**: the fix-verdict findings of the last round left uncommitted, the findings a no-progress round kept repeating, and the problems the fix check reported. Leave them unfixed, so no code reaches the PR without a review or a fix check behind it, and report them to the user in chat when the run finishes.
