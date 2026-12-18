---
name: retro
description: "Look back over this repo's coding sessions since the last retro and open one ticket proposing changes to the agent's environment: abilities that stop it waiting on a human, and rules that catch its mistakes."
disable-model-invocation: true
---

# Retro

A retro reads the session logs of the current repo that no earlier retro has read, finds the moments where the agent got stuck or got something wrong, and proposes changes to its **environment**: docs, checks, tools, permissions, and steering files, not the product code. It works in two directions:

- **Capability**: give the agent what it lacked, so next time it finishes the work without waiting on a human.
- **Tighten**: turn its mistakes into rules, prefer an automated check over a written rule, and fix rules that got in the way.

A retro proposes only what a real problem in a session calls for. Every proposal traces to a session ID and a timestamp where the problem shows. A batch of smooth sessions yields no proposals, and that is a good result: report it and move the cursor.

The issue tracker and triage labels should have been provided to you. If not, tell the user to run the "setup-the-broken-skills" skill and stop.

## 1. Load the cursor

The **cursor** records, per session, the timestamp of the last log entry a retro has read, so a session resumed after its retro still gets its new part read. It lives outside the repo, keyed by the repo's `origin` remote, so every clone and worktree of the repo shares it:

- Key: the `origin` URL reduced to `host/owner/name`, for example `github.com/acme/api`.
- File: `~/.the-broken-skills/retro/<key with each / replaced by __>.json`.

```json
{
  "repo": "github.com/acme/api",
  "since": "2026-12-11T00:00:00Z",
  "sessions": {
    "claude-code:<session-id>": "2026-12-18T02:31:21.404Z",
    "codex:<session-id>": "2026-12-14T02:51:18.712Z"
  }
}
```

When the file does not exist, this is the first retro for the repo: ask the user from which date to start, offering 7 days ago as the default, and use the answer as `since`. When the repo has no `origin`, ask the user for a key.

Done when you hold `since` and the per-session timestamps.

## 2. Pick the batch

List every session of this repo on this machine, from every harness: Claude Code, Codex, and Pi. A session belongs to the repo when its working directory is the repo root or any of its worktrees. Read the reference for each harness before reading its logs, because each stores sessions differently:

- Claude Code: `references/claude-code.md`
- Codex: `references/codex.md`
- Pi: `references/pi.md`

A session is **pending** when it has entries newer than its cursor timestamp, or, with no cursor entry, newer than `since`. Drop every session that invoked retro, because it holds other sessions' findings and would repeat them. Sort the pending sessions by their first unread entry and take the oldest 10 as the batch; the rest wait for the next retro.

Done when the batch lists each session's harness, ID, file, and the time range of its unread entries, and you have told the user how many pending sessions remain after it.

## 3. Find the moments

Read the unread part of every session in the batch, to its last entry, and note each **moment**: a point where a problem shows in the log. Signals of a moment:

- The agent asked the user to run, test, check, or look at something.
- The user corrected the agent, rejected its work, or repeated an instruction.
- A tool call failed, or a permission was denied.
- The agent spent many turns searching for a file or a fact, or retried the same command.
- The agent broke a rule from the repo's steering files, or a rule stopped work the task needed.

Record each moment with the session ID, the timestamp, what happened, and which category below it fits. A moment that fits no category is not a finding.

When you can start subagents, give each a fresh context window and two or three sessions of the batch, along with the reference for their harness, the signal list, and the category table; have each return its moments in the format above. Without subagents, read the sessions one at a time yourself.

Done when every session in the batch has been read to its last entry and its moments recorded, or recorded as none.

## 4. Turn moments into proposals

For each moment, find the change to the environment that would have prevented it. Check the repo before proposing, so the proposal fits what exists:

- Read the repo's own checks first: its lint, typecheck, and test scripts, its pre-commit hooks, and its CI workflows. An existing check that is unwired or broken is the proposal, not a new one.
- Read the steering files (`AGENTS.md`, `CLAUDE.md`, the docs they point to). A rule the agent broke that already exists is a "rule ignored" finding, not a new rule.
- Drop a moment the repo has already fixed since the session.

Merge moments from different sessions that one change would fix into one proposal; more sessions behind it raise its severity. Then classify a mistake before writing a rule for it. A **mechanical** mistake (a banned API, an import shape, a file location, a command that must run first) gets a deterministic check: a lint rule, a hook, or a CI job, whichever the repo's tooling makes cheapest. Only a **judgement** call that no check can catch becomes prose, in the coding standards the reviewer reads. `AGENTS.md` and `CLAUDE.md` load into every session, so propose adding to them only navigation pointers.

Done when every moment is either part of a proposal or dropped with a reason.

### Categories

| Direction | Category | The session shows | Typical proposal |
|---|---|---|---|
| Capability | Self-verification | The agent asked the user to test or run something, such as checking a UI | A guide naming one way to verify this kind of work, a test tool, or a simulated environment |
| Capability | Information access | The agent guessed because it could not see logs, an environment, or docs | A log script, read-only access, a docs source |
| Capability | Tooling | A missing CLI or MCP, or a tool call that cost many tokens | A new tool or a leaner script |
| Capability | Permission friction | The user approved the same command again and again | An allowlist entry in the agent's settings |
| Capability | Navigation | Many turns spent finding a file or a fact | A navigation pointer in a steering file or doc |
| Tighten | Mistake to rule | The agent got something wrong | A check for a mechanical mistake, a coding standard for a judgement call |
| Tighten | Broken guardrail | An existing check is unwired or broken, or the repo has no guardrail at all | Wire the check into a hook or CI |
| Tighten | Rule ignored | The agent broke a rule that already exists | Sharper wording for the rule, or a check in its place |
| Tighten | Rule conflict | A rule blocked needed work, contradicted another rule, or the user overrode it | Fix or delete the rule |
| Prune | No-op and bloat | Steering-file lines that change nothing versus the agent's default, or files too long to follow | Delete the lines, move material behind a pointer |

### Severity

- **High**: the agent stopped and waited on a human, or a wrong result reached a commit or the user.
- **Medium**: the agent lost many turns or tokens but recovered on its own.
- **Low**: friction or cleanup.

## 5. Publish the ticket

Show the user the proposals as a table sorted by severity, highest first. When there is at least one proposal, open one ticket in the repo's issue tracker, labelled `needs-triage`, and give the user its link. The user approves and shapes proposals in the ticket's comments, so open it without waiting for approval here. When there are no proposals, open no ticket and say so.

Title: `Retro <first date> – <last date>: <N> proposals`, with the dates of the batch's earliest and latest unread entries.

```markdown
## Sessions read
One line per session: harness, ID, time range read.

## Proposals
| # | Severity | Direction | Category | Problem | Evidence | Proposal |
Evidence is the session ID and timestamp of each moment behind the proposal.

## How to approve
Comment with the numbers to do, and any changes to them. Shape larger ones in this ticket before work starts.
```

Done when the ticket is open and linked to the user, or the user has been told there are no proposals.

## 6. Save the cursor

Write the cursor file: for every session in the batch, set its entry to the timestamp of its last entry read, and create the file and its folder when missing. Write it only after step 5 finishes, so a failed publish leaves the batch to be read again.

Done when the file holds an entry for every session in the batch.
