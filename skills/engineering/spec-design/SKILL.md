---
name: spec-design
description: Settle the solution for a framed request or a phase ticket, from behaviour and contracts to technical design, until it can be written as one spec, then hand it to to-spec and review-spec. Use only when the shape skill routes a request or a phase to a spec.
---

# Spec Design

With the frame settled, settle the solution: behaviour, contracts, and technical design. The gap between the codebase and the goal sets how much design the plan needs. A small gap that touches data integrity, security, or concurrency still needs depth.

When the work is a phase ticket, its boundary and acceptance evidence are the frame, and its deferred questions join the frontier. A new capability the phase needs goes to the roadmap's deferred list; when the boundary itself must change, fix the roadmap first.

## Settle or leave

Load the "design-contracts" skill. Before a candidate question enters the frontier, judge it by its consequence: a **settle-now** decision is one whose wrong answer, found during implementation, would force rework outside the part being built, or change what a user or another outcome was promised. Any other decision is **leavable**: it becomes a proposed **left decision**, shown in the convergence round, not a question for now. A left decision is settled once the user agrees, and the spec lists it as the implementer's to make.

Run the Design It Twice comparison from "codebase-design" only when the user asks for it.

## Converge

Planning is done when all of these hold:

- One feasible solution meets the requirements.
- Every settle-now decision is settled.
- **What the outcomes share** is listed and settled: every piece of data, interface, code layout, or module boundary that more than one outcome relies on, each with the module that owns it and its contract as "design-contracts" defines it.
- The testing seams are proposed, as the "tdd" skill says to choose them.
- No open question or fog would leave the implementation unsafe or unverifiable.

This replaces the grilling stop of an empty frontier: leavable questions stay unasked. Then run a convergence round in the grilling format: the goal and scope as agreed, the list of what the outcomes share, the testing seams, and every decision you propose to leave to implementation, each of which the user may pull back into the tree. Say that confirming the round agrees the seams, which no later skill asks about again, and starts the spec. Log each confirmed seam as a `testing` node.

When the user answers the convergence round with input that reshapes the tree, as "grilling" describes, the round is not confirmed: reshape the map, keep grilling, and run a fresh convergence round once the conditions above hold again.

## Hand off

When the user confirms the convergence round, stop the log as [PLANNING-LOG.md](../shape/PLANNING-LOG.md) says, then:

1. Load the "to-spec" skill. Publish the spec as its own issue: a sub-issue of the phase ticket when shaping a phase, standing alone otherwise.
2. Load the "review-spec" skill on the published spec.
3. When the plan has a checkpoint, close it with a comment that links the spec. When shaping a phase, set the phase ticket's status line to `Status: shaped` with a link to the spec.

Then end the session; the user calls `/to-tickets` on the spec when ready.

Done when the spec is published and reviewed, the checkpoint, if any, is closed, and a phase ticket, if any, links the spec.

## Logging the session

Log the session by [PLANNING-LOG.md](../shape/PLANNING-LOG.md).