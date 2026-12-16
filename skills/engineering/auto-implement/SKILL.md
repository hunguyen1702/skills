---
name: auto-implement
description: "Implement one ticket, then review and fix it in a loop until the review is clean, and open a PR ready for review."
argument-hint: "<ticket> [--max-rounds N]"
disable-model-invocation: true
---

# Auto Implement

Build one ticket and get it through code review without the user in the loop, stopping for them only when a review finding would change what they already settled.

## Never block on the human

Work by [NEVER-BLOCK-ON-THE-HUMAN.md](NEVER-BLOCK-ON-THE-HUMAN.md) for the whole run.

## 1. Implement

Follow every section of [TICKET-IMPLEMENTATION.md](../implement/TICKET-IMPLEMENTATION.md), and record the commit the ticket's branch started from.

Done when the ticket is committed and you hold its starting commit.

## 2. Review and fix in a loop

Follow [REVIEW-LOOP.md](REVIEW-LOOP.md) on the ticket's branch, with the starting commit as the fixed point, handling the findings in this session.

## 3. Finish

Unless the loop ended blocked, push the branch and open a PR ready for review against the base the ticket's branch started from, with a body written by the "pr" skill. Link the ticket so that merging the PR closes it.

When it ended blocked, open no PR. Report the escalated findings with the questions to answer.

Either way, report the commits, the follow-up issues created, the open findings, and the rejected and nit findings left unfixed.
