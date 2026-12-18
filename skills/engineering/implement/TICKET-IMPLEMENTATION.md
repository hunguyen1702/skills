# Ticket Implementation

How to build one ticket, shared by the "implement" and "auto-implement" skills.

The issue tracker should have been provided to you. If not, tell the user to run the "setup-hungnguyen-skills" skill.

## 1. Take one ticket

Build exactly one ticket, the unit the "to-tickets" skill produces, so the change stays reviewable on its own. Fetch it from the issue tracker with its comments and the spec it belongs to, then state its title. When the user passes several tickets, a spec with tickets, or an ambiguous reference, ask which one ticket to build.

Done when you hold one ticket, its acceptance criteria, and its spec.

## 2. Check blockers and branch

A ticket builds on the work of the tickets that block it. A blocker is done when it is closed, its PR is merged, or its work is already in the base branch you were given.

- Every blocker done: the base is the branch you were given, or the default branch.
- An open blocker without a PR: stop, and tell the user which blocker is still open.
- Every open blocker has an open PR, and all those PRs share one head branch: propose stacking on that branch, and ask the user whether to continue. Stop when they decline.
- Open blockers on different branches: stop, and tell the user they cannot be stacked.

Unless you are already on a branch made for this ticket, create one from the base, named as [PUBLIC-REFERENCES.md](../commit-changes/PUBLIC-REFERENCES.md) says.

Done when you are on a branch for the ticket whose base holds every blocker's work.

## 3. Build

Load the "lean-change" skill and follow it for every choice the ticket and spec leave open.

Load the "tdd" skill wherever the work can be built test-first. The seams in the spec's Testing Decisions are already agreed with the user.

Run typechecking and single test files regularly, and the full test suite once at the end.

Done when every acceptance criterion holds and the full suite passes.

## 4. Commit

Load the "commit-changes" skill and commit to the ticket's branch.

Done when every change for the ticket is committed.
