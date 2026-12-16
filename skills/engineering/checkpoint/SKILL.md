---
name: checkpoint
description: Save the state of a planning session into the plan's checkpoint issue, so another person or machine can resume it from the tracker.
disable-model-invocation: true
---

# Checkpoint

A **checkpoint** is one issue that holds everything a planning session knows, so a fresh session can continue the plan without the conversation or the session log, which stays on this machine. A plan has one checkpoint, and each save rewrites it. The "shape" skill resumes a plan from it.

The issue tracker should have been provided to you, with its "Planning operations". If not, tell the user to run the "setup-hungnguyen-skills" skill and stop. Create each label on first use.

## Save

Find the plan's checkpoint: the one linked in the session log's References, or, when shaping a phase, the phase's checkpoint. Rewrite its body when it exists; otherwise create it, as a sub-issue of the phase ticket when shaping a phase and standing alone otherwise. Label it `checkpoint:<skill>` with the planning skill running now ("shape", "roadmap-breakdown", or "spec-design"), replacing an older `checkpoint:` label.

Write the body from everything this session holds: the messages exchanged, the files and docs read, sub-agent reports, and the session log. A reader with none of that must be able to continue. Each item stands on its own; "as settled in Q6" is not an item.

```markdown
## Frame
Problem, goal with acceptance criteria, scope (in, out, deferred), outcomes.

## Decisions
Each settled decision with its reason, and each decision left to implementation.

## Open questions
Each question that is still open, and what it waits on: a decision, a blocker ticket (linked), or fog.

## References
Files, docs, issues, and commits that the items above rest on.

## Next
The skill that resumes this plan, and the command to run once every blocker is closed.
```

Then link the checkpoint in the session log's References, so the next save finds it.

Done when the checkpoint is open with the label of the running skill, its body holds the current state, and the session log links it.
