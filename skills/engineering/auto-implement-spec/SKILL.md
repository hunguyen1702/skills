---
name: auto-implement-spec
description: "Implement every ticket of a spec, review and fix each ticket in its own loop before it merges, and open one PR ready for review."
argument-hint: "<spec> [--max-rounds N]"
disable-model-invocation: true
---

# Auto Implement Spec

Build a whole spec as many auto-implement runs at once: every ticket gets through its own review loop before it merges into the integration branch, and the user is pulled in only for the ticket that needs them.

Follow every section of [SPEC-IMPLEMENTATION.md](../implement-spec/SPEC-IMPLEMENTATION.md), with the review below between building a ticket and merging it.

## Never block on the human

Work by [NEVER-BLOCK-ON-THE-HUMAN.md](../auto-implement/NEVER-BLOCK-ON-THE-HUMAN.md) for the whole run.

## Review each ticket before it merges

When an implementer reports its ticket done, follow [REVIEW-LOOP.md](../auto-implement/REVIEW-LOOP.md) on that ticket's worktree, with the integration branch as the fixed point: the implementer merged its tip in, so the diff holds this ticket's work only. `--max-rounds` applies to each ticket.

Have each round's findings handled by a fresh fixer subagent with a fresh context window in the ticket's worktree, briefed with the review report, the ticket, and the spec. Have it return escalated findings to you instead of asking the user, since a subagent cannot reach them. When you cannot start subagents, handle the findings in this session.

A ticket whose loop ends clean goes to the merger. Tickets review independently, so one ticket's loop never holds up another's.

## A ticket that needs the user

When a ticket's loop ends any other way (an escalated finding, the round limit with fixes left, or no progress), pause that ticket and every ticket it blocks, and tell the user at once: the ticket, why its loop stopped, and the questions to answer. Keep building and reviewing the tickets that do not depend on it. Once the user answers, carry the ticket on from where it paused.

## Finish

When every ticket is merged, push the integration branch and open a PR ready for review against the default branch, with a body written by the "pr" skill. Link every ticket so that merging the PR closes them.

While any ticket is unmerged, open no PR. Report the paused tickets with their open findings.

Either way, report the tickets merged, the follow-up issues created, and the rejected and nit findings left unfixed.
