# Spec branch

Read this when Size picks spec. It settles the solution, logs the decision map, and ends in a spec.

**Left decision**: a decision the user agreed to hand to implementation. It is settled, and the spec lists it as the implementer's to make.

## Aim the questions

With the frame settled, settle the solution: behaviour, contracts, technical design. The gap between the codebase and the goal sets how much design the plan needs. A small gap that touches data integrity, security, or concurrency still needs depth.

## Settle or leave

Load the "design-contracts" skill. Before a candidate question enters the frontier, judge whether it is a settle-now or a leavable decision, as that skill defines them. A leavable one becomes a proposed left decision, shown in the convergence round, not a question for now.

Run the Design It Twice comparison from "codebase-design" only when the user asks for it.

## Log the decision map

When you close the round in which the first decision settles, add a `## Decision Map` section to the journal log after `## Decisions`, starting with the comment below. The comment carries the rules, so "to-spec", "review-spec", and a later session can read the map without this skill:

````markdown
## Decision Map

<!-- Kept by the "shape" skill. One node per settled decision: ID["type: what was settled"]. Declare nodes first, then edges A --> B where B builds on A. Reshape freely; dropped and superseded decisions stay out. Spec section per type: goal = Problem Statement and Solution; scope = Solution and Out of Scope; requirement = User Stories; business, contract, technical = Implementation Decisions; testing = Testing Decisions; left = decisions left to implementation. -->

```mermaid
flowchart TD
  G1["goal: ..."]
  R1["requirement: ..."]
  G1 --> R1
```
````

- One node per settled decision, left decisions included. The label says what was settled in a few words, quoted so brackets and colons do not break the syntax. The rationale stays in the log's Decisions.
- Types: `goal`, `scope` (out and deferred items too), `requirement` (behaviour a user or caller sees), `business` (a domain rule or invariant), `contract` (agreed behaviour at a seam), `technical`, `testing` (a seam the tests run at), `left`.
- Draw `A --> B` when B was decided on the basis of A.
- Reshape when you close each round: merge, split, relabel, and rewire nodes so the map shows the plan as it stands, not the order it was settled in. Keep the ID of every node that survives.
- Dropped and superseded decisions stay out of the map; the journal keeps their history.

Open questions stay in the log's Open Questions: a blocked question with `← depends on <node or question>`, fog tagged `[fog]` with what it depends on, a blocker tagged `[blocker]`.

## Converge

Planning is done when all of these hold:

- Problem, goal, scope, and acceptance criteria are agreed.
- One feasible solution meets the requirements.
- Every settle-now decision is settled.
- Contracts are settled, as "design-contracts" defines it. Sketch the slices from the requirements to find the seams that more than one slice uses.
- The testing seams are proposed: the highest seams the tests can run at, existing ones before new ones, as few as possible.
- No open question or fog would leave the implementation unsafe or unverifiable.

This replaces the grilling stop of an empty frontier: leavable questions stay unasked. Then run a convergence round in the grilling format: the goal and scope as agreed, the testing seams, and every decision you propose to leave to implementation, each of which the user may pull back into the tree. Say that confirming the round agrees the seams, which no later skill asks about again, and starts the spec. Log each confirmed seam as a `testing` node.

The user's agreement to an ordinary round settles that round's questions only. When the user answers the convergence round with input that reshapes the tree, as "grilling" describes, the round is not confirmed: reshape the map, keep grilling, and run a fresh convergence round once the conditions above hold again.

When the user confirms the convergence round, load the "to-spec" skill. It writes the spec into the plan issue, or into the phase ticket when shaping a phase, then runs "review-spec". The session ends there; the user calls `/to-tickets` on the spec when ready.
