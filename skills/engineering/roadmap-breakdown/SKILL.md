---
name: roadmap-breakdown
description: Break a framed request that is too large for one spec into a roadmap of phases, each a spec one session can plan and build, and publish them as phase tickets. Use only when the shape skill routes a request to a roadmap.
---

# Roadmap Breakdown

Turn a framed request into phases. A **phase** is a group of outcomes that one session can plan into a spec, and that can be verified on its own. The roadmap settles only what changes the phase table; every other question waits for the phase that owns it.

The structure has two levels: a roadmap, then its phases. A phase never becomes a roadmap.

## Depth filter

Ask a question, or start a blocker, only when different answers lead to a different phase table: different boundaries, order, dependencies, acceptance evidence, or feasibility of the whole goal. Before asking, name which answer changes which part of the table. When every answer leads to the same table, add the question to the deferred questions of the phase that owns it.

## Group outcomes into phases

Group the outcomes so that each phase:

- **Can be verified alone**: a test or demo shows it done without a later phase.
- **Fits one session**: its planning and its spec fit in one agent session of about 100K tokens. A phase that needs more splits again.
- **Holds what it relies on**: a choice that most phases rely on, such as the stack, the code layout, or a shared data model, goes to a foundation phase that blocks them.

A phase is final when a further split would leave a part that cannot be verified alone.

## Converge

The roadmap is done when all of these hold:

- Every outcome sits in exactly one phase.
- Every phase is final, and has its dependencies, its acceptance evidence, and its deferred questions.
- No open question would change the phase table.

Then run a convergence round in the grilling format: the phase table, with each phase's one-line intent, in, deferred, and dependencies. When the user confirms, stop the log as [PLANNING-LOG.md](../shape/PLANNING-LOG.md) says, then publish.

## Publish

Read the tracker's "Planning operations" for the commands. Do not use "to-tickets".

**Roadmap parent** (label `plan:roadmap`): the frame, then a table that links each phase. The phase ticket holds its status, so the table does not.

| ID | Intent (one line) | In / deferred | Depends on | Link |
|---|---|---|---|---|

IDs never change once published.

**Phase ticket** (label `plan:phase`, sub-issue of the roadmap, blocked by the phases it depends on):

```markdown
## Boundary
What this phase covers, and what it leaves to other phases.

## Acceptance evidence
What shows the phase is done, checkable by a test or demo.

## Deferred questions
Questions this phase owns, not yet asked.

Status: not refined
```

When the plan has a checkpoint, close it with a comment that links the roadmap. Then give the user the command to shape the first phase with no open dependency (`/shape <phase>`), and end the session.

Done when the roadmap and every phase ticket are published, and the user has the command for the first phase.

## Logging the session

Log the session by [PLANNING-LOG.md](../shape/PLANNING-LOG.md).