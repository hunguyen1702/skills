---
name: quick-change
description: "Make a small change asked for in chat, with no ticket or spec: build it lean and test-first on a new branch, review and fix it in a loop until the review is clean, and open a PR ready for review."
argument-hint: "<request> [--base <branch>] [--max-rounds N]"
disable-model-invocation: true
---

# Quick Change

Take a change the user asks for on the spot, one that never went through planning, through the same build and review discipline as a ticket, stopping for the user only when the request is unclear or outgrows a quick change.

## 1. Start from a clean tree

Check the working tree before anything else. When it holds uncommitted changes, stop and list the files, so unrelated work never slips into this change's branch or PR; the user decides what to do with them.

Done when the working tree is clean.

## 2. Write the criteria

The criteria stand in for a ticket and spec: they are what the build must reach and what every review round judges against. Turn the request into one to three done criteria, each one an observable behaviour or state, and state them to the user. Go on without waiting for approval. Ask first only when the request can be read two ways, and give each reading with the change it leads to.

Done when the criteria are stated and no reading of the request is left open.

## 3. Branch

Create a new branch from `--base`, or from the default branch when none is given, named as [PUBLIC-REFERENCES.md](../commit-changes/PUBLIC-REFERENCES.md) says, so the change ships on its own and never mixes with work in progress. Record the commit the branch starts from: it is the fixed point every review round diffs against.

Done when you are on the new branch and hold its starting commit.

## 4. Build

Load the "lean-change" skill and follow it for every choice the criteria leave open.

Load the "tdd" skill wherever the change can be built test-first. A seam the existing tests already exercise counts as confirmed. Ask the user before testing at a new seam.

Load the "codebase-design" skill only when the change adds a module or changes a module's interface.

When the change outgrows a quick change, because its blast radius (as "lean-change" defines it) reaches beyond the criteria or it needs a decision the user has not made, stop and tell the user why. Suggest planning it first, and ask whether to go on as a quick change. Stop when they decline.

Run typechecking and single test files regularly, and the full test suite once at the end. Then load the "commit-changes" skill and commit to the branch.

Done when every criterion holds, the full suite passes, and every change is committed.

## 5. Review and fix in a loop

Follow [REVIEW-LOOP.md](../auto-implement/REVIEW-LOOP.md) on the branch, with the starting commit as the fixed point, handling the findings in this session. Wherever it asks for the ticket and spec, pass the user's request and the criteria instead, so code review and the findings handler judge against them.

## 6. Finish

Unless the loop ended blocked, push the branch and open a PR ready for review against the base, with a body written by the "pr" skill. Put the request and the criteria in the body, since no ticket records them.

When it ended blocked, open no PR. Report the escalated findings with the questions to answer.

Either way, report the commits, the follow-up issues created, the open findings, and the rejected and nit findings left unfixed.
