---
name: checkpoint
description: Save a planning session into a checkpoint issue with its blocker tickets, or resume a plan from one, so a new session continues where the last stopped. Use only inside the shape, roadmap-breakdown, or spec-design skills, when a round raises work that needs its own session, when the user stops or hands off, or when shape resumes a plan.
---

# Checkpoint

A **checkpoint** is one issue that holds everything a planning session knows, so a fresh session can continue from it without the conversation. Its **blockers** are the tickets that must close before planning goes on.

The issue tracker should have been provided to you, with its "Planning operations". If not, tell the user to run the "setup-hungnguyen-skills" skill and stop. Create each label on first use.

## Labels

| Label | Issue |
|---|---|
| `checkpoint:shape`, `checkpoint:roadmap-breakdown`, `checkpoint:spec-design` | A checkpoint, labelled by the skill that was running when it was saved |
| `blocker:research`, `blocker:prototype`, `blocker:task` | A blocker |
| `plan:roadmap` | A roadmap parent ticket |
| `plan:phase` | A phase ticket |

## Save a checkpoint

Save one when a round raises a prototype or task blocker, when the user stops or asks for a handoff, or when planning must move to a new session. A research blocker whose sub-agent reports back in this session needs no checkpoint. Save at most one checkpoint per round.

Write the body from everything this session holds: the messages exchanged, the files and docs read, sub-agent reports, and the journal log. A reader with none of that must be able to continue. Each item stands on its own; "as settled in Q6" is not an item.

```markdown
## Frame
Problem, goal with acceptance criteria, scope (in, out, deferred), outcomes.

## Decisions
Each settled decision with its reason, and each decision left to implementation.

## Open questions
Each question that is still open, and what it waits on: a decision, a blocker, or fog.

## References
Files, docs, issues, commits, and the journal log path that the items above rest on.

## Next
The skill that resumes this checkpoint, and the command to run once every blocker is closed.
```

Place the checkpoint:

- When shaping a phase, make it a sub-issue of the phase ticket.
- Otherwise, the first checkpoint stands alone.
- A new checkpoint starts with `Supersedes #<n>` naming the previous one; close the previous one with a comment that points to the new one.

Done when the checkpoint is open with the label of the running skill, each blocker is linked to it, and the previous checkpoint is closed.

## Create a blocker

A blocker is a sub-issue of the checkpoint that blocks it. Its body holds the question, why the plan waits on it, and what a finished answer looks like. Pick the type by what resolves it:

- **Research** (agent alone): a fact that lives outside this repo, in docs, third-party APIs, or other knowledge bases. Create the ticket, then start a background sub-agent with a fresh context window that loads the "scout" skill to answer it now. When it reports, comment the answer on the ticket, close it, and bring the questions it blocked into the next round. A fact inside the repo needs no ticket: a sub-agent looks it up during the round.
- **Prototype** (with the user): a question only building something can answer, such as whether a state model holds, how a UI should look, or whether a library fits. Resolved in its own session with the "probe" skill.
- **Task** (agent alone, or a checklist for the user): work that must happen before a decision can be made, with nothing to decide, such as provisioning access or moving data so its shape can be seen. Resolved when the work is done; the answer records what was done and the facts later decisions need.

Tag the questions each blocker gates as blocked in the journal's Open Questions.

## Resume

Given any issue of a plan (a phase, a checkpoint, or a blocker), follow its links to the latest open checkpoint. Read its body and list its open blockers.

1. Run every open research blocker in parallel with background sub-agents, as in Create a blocker.
2. When a prototype or task blocker is open, resolve the newest one that no open issue blocks in this session, then save a new checkpoint and end the session with the command to resume. Resolve one per session, so each starts with a clean context.
3. When every blocker is closed, read their answers and load the skill the checkpoint's label names, carrying the checkpoint body as the session's starting state.

Without sub-agents, run research blockers one by one in this session.

Done when every blocker is closed and the named skill is loaded, or one blocker is resolved and a new checkpoint holds the result.
