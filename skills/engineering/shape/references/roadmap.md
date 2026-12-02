# Roadmap branch

Read this when Size picks roadmap, or when the issue has the label `plan:roadmap` or `plan:phase`. The structure has two levels: a roadmap, then its phases. A phase never becomes a roadmap.

## Depth filter

Ask a question, or start a scout or probe, only when different answers lead to a different phase table: different boundaries, order, dependencies, acceptance evidence, or feasibility of the whole goal. Before asking, name which answer changes which part of the table. When every answer leads to the same table, add the question to the deferred-questions list of the phase that owns it. A stack choice that several phases use belongs to the foundation phase.

## Converge

The roadmap is done when all of these hold:

- The frame is settled.
- Every outcome sits in exactly one phase.
- Every phase is final by the phase-boundary rule in `SKILL.md`.
- Every phase has its dependencies, its acceptance evidence, and its deferred questions.
- No open question would change the phase table (the depth filter).

Then run a convergence round in the grilling format: the phase table, with each phase's one-line intent, in, deferred, and dependencies. When the user confirms, publish.

## Publish

Turn the plan issue into the roadmap parent ticket, then create the phase tickets as its sub-issues. Do not use "to-tickets". Read the tracker's "Planning operations" for the commands. Then end the session.

**Roadmap parent** (rewrite the plan issue body; swap the label `plan` for `plan:roadmap`): the frame, then a shallow table:

| ID | Intent (one line) | In / deferred | Depends on | Status | Link |
|---|---|---|---|---|---|

IDs never change once published. Status is `not refined`, `shaped`, or `done`.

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

## Shaping a phase

Start by reading the roadmap and the finished phases. When a finished phase changed something this phase relies on, fix the roadmap first, then the phase ticket. The boundary of a phase stays fixed. A new capability goes to the roadmap's deferred list. When the scope must change, fix the roadmap first. Shape the phase as it stands: do not size it again as a roadmap. Write the spec into the phase ticket, and set its status to `shaped`.
