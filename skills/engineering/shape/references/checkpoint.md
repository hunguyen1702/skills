# Checkpoint

Read this when a checkpoint is due, when the issue has the label `plan`, `plan:scout`, or `plan:probe`, or when you create a blocker.

Read the tracker's "Planning operations" for the commands. Create each label on first use.

## Labels

| Label | Kind |
|---|---|
| `plan` | Plan not yet sized, or on the spec branch |
| `plan:roadmap` | Roadmap parent ticket |
| `plan:phase` | Phase ticket |
| `plan:scout`, `plan:probe` | Blocker |

## Plan issue

Each plan has one plan issue, created at the first checkpoint. At every checkpoint, rewrite the whole body instead of appending:

```markdown
## Frame
Problem, goal with acceptance criteria, scope, outcomes.

## Decision map
Snapshot of the journal's map.

## Open questions
Frontier, blocked, and fog items, each with what it depends on.

## Blockers
Links to the open blocker tickets.

## Journal
Path of the journal log.
```

The journal keeps the working decision map. On resume, when the log file exists on this machine, continue in it. Otherwise start a new log from the issue body.

## Create a blocker

Make a ticket with the label `plan:scout` or `plan:probe`, as a sub-issue of the plan issue, blocking the questions it gates. The body holds the question, why its answer matters to the plan, and what a finished answer looks like. Tag the questions it gates as blocked in the journal's Open Questions, then close the round as `SKILL.md` describes.

## Resolve a blocker

This runs only in a session started on the blocker ticket itself, never in the session shaping its plan. Given a `plan:probe` ticket, load the "probe" skill and run the probe, or guide the user through it when they must try it. Given a `plan:scout` ticket, resolve every open scout of the same plan in parallel with subagents, each with a fresh context window; without subagents, resolve them one by one. Write each result into its ticket as a comment, then close the ticket. A result is the answer, its confidence, and its sources.

## Resume

Given a plan issue, read its body, then list its open blockers. When any is open, list each with the command to run (`/shape <blocker>`) and stop. When all are closed, read their results and continue from the open questions.
