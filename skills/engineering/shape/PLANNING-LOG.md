# Planning log

Shape, spec-design, and roadmap-breakdown log a planning session the same way, so the plan survives a move to a new session whichever of them started it.

## Start the log

When the skill starts, load the "journal" skill unless it is already logging this session. Then run `python3 <shape>/scripts/context_watch.py on`, where `<shape>` is the folder containing this file, so a hook warns the user each turn once the session's context passes 250K tokens.

## Record each answer

After each user answer, before you ask, research, or run anything else, record what the answer settled, by the journal skill's rules. A question that must wait for a later planning step goes in the log's Open Questions.

## Stop the log

When the user confirms the convergence round, load the "journal" skill with `off` before you publish anything. From then on the published spec or roadmap is the plan's record, so the log stops before the publishing skills run: a change settled after this point, such as a fix from "review-spec", goes into the published issue, not the log. The log file stays, and "to-spec" still reads it.

## Keep the decision map

When you close the round in which the first decision settles and the log has no `## Decision Map` section, add one after `## Decisions`, starting with the comment below. The comment carries the rules, so any later reader can keep or read the map:

````markdown
## Decision Map

<!-- One node per settled decision: nN["type: <the decision's title in Decisions>"]. nN (n1, n2, ...) is a map-only ID that appears nowhere else in the log or the chat. Declare nodes first, then edges A --> B where B builds on A. Reshape at each round close; dropped and superseded decisions stay out. The node is an index: find the decision, its reason, and its detail by its title in the log's Decisions. Types: goal, scope, requirement, business, contract, technical, testing, left. -->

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
