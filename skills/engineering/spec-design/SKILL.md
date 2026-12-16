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

## Log the decision map

When you close the round in which the first decision settles, add a `## Decision Map` section to the journal log after `## Decisions`, starting with the comment below. The comment carries the rules, so any later reader can keep or read the map:

````markdown
## Decision Map

<!-- One node per settled decision: nN["type: <the decision's title in Decisions>"]. nN (n1, n2, ...) is a map-only ID that appears nowhere else in the log or the chat. Declare nodes first, then edges A --> B where B builds on A. Reshape freely; dropped and superseded decisions stay out. The node is an index: find the decision, its reason, and its detail by its title in the log's Decisions. Types: goal, scope, requirement, business, contract, technical, testing, left. -->

```mermaid
flowchart TD
  n1["goal: ..."]
  n2["requirement: ..."]
  n1 --> n2
```
````

- One node per settled decision, left decisions included. The label is the type and the decision's title in Decisions, word for word, so a search for the title finds both; quote it so brackets and colons do not break the syntax.
- Types: `goal`, `scope` (out and deferred items too), `requirement` (behaviour a user or caller sees), `business` (a domain rule or invariant), `contract` (agreed behaviour that more than one outcome relies on), `technical`, `testing` (where the tests run), `left`.
- Draw `A --> B` when B was decided on the basis of A.
- Reshape when you close each round: merge, split, relabel, and rewire nodes so the map shows the plan as it stands. Keep the ID of every node that survives.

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

When the user confirms the convergence round:

1. Load the "to-spec" skill. Publish the spec as its own issue: a sub-issue of the phase ticket when shaping a phase, standing alone otherwise.
2. Load the "review-spec" skill on the published spec.
3. Close the latest checkpoint with a comment that links the spec. When shaping a phase, set the phase ticket's status line to `Status: shaped` with a link to the spec.

Then end the session; the user calls `/to-tickets` on the spec when ready.

Done when the spec is published and reviewed, the checkpoint is closed, and a phase ticket, if any, links the spec.
