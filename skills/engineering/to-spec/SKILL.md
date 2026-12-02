---
name: to-spec
description: "Turn the current conversation into a spec and publish it to the project issue tracker: synthesis of what you've already discussed, asking only for testing seams the discussion left unagreed. Use when the user asks for a spec from the discussion, or when the shape skill's convergence round is confirmed. Not for planning that is still open, or for breaking a spec into tickets."
---

This skill takes the current conversation context and codebase understanding and produces a spec. Synthesize what you already know instead of interviewing the user; the one question allowed is the testing seams in step 2.

The issue tracker and triage label vocabulary should have been provided to you. If not, tell the user to run the "setup-hungnguyen-skills" skill.

When a journal log of this plan has a `## Decision Map`, the map is the checklist of what the spec must carry. Its comment says which spec section each node type belongs in. Done when every node appears in its section, and every `left` node in the list of decisions left to implementation.

## Process

1. Explore the repo to understand the current state of the codebase, if you haven't already. Use the project's domain glossary vocabulary throughout the spec, and respect any ADRs in the area you're touching.

2. Settle the seams the tests will run at, because "tdd" treats the seams in the spec as agreed and does not ask during implementation. When the conversation or the decision map's `testing` nodes already agree them, use those as they are. Otherwise propose them, preferring existing seams to new ones, the highest seam possible, and as few as possible (ideally one), and confirm them with the user in one question. Done when every seam in the spec is one the user agreed.

3. Write the spec using the template below, then publish it to the project issue tracker. When the "shape" skill gave you a plan issue or a phase ticket, write the spec into that issue instead of creating a new one, and keep its `plan` labels. Apply the `ready-for-agent` triage label - no need for additional triage.

4. Load the "review-spec" skill to check the published spec against the plan.

<spec-template>

## Problem Statement

The problem that the user is facing, from the user's perspective.

## Solution

The solution to the problem, from the user's perspective.

## User Stories

A LONG, numbered list of user stories. Each user story should be in the format of:

1. As an <actor>, I want a <feature>, so that <benefit>

<user-story-example>
1. As a mobile bank customer, I want to see balance on my accounts, so that I can make better informed decisions about my spending
</user-story-example>

This list of user stories should be extremely extensive and cover all aspects of the feature.

## Implementation Decisions

A list of implementation decisions that were made. This can include:

- The modules that will be built/modified
- The interfaces of those modules that will be modified
- Technical clarifications from the developer
- Architectural decisions
- Schema changes
- API contracts
- Specific interactions
- Contracts at seams that more than one slice or module relies on: failure semantics, and what each caller can count on afterwards
- Which module owns each domain invariant, and how it is enforced
- Decisions deliberately left to implementation, so the implementer knows they are theirs to make

Do NOT include specific file paths or code snippets. They may end up being outdated very quickly.

Exception: if a prototype produced a snippet that encodes a decision more precisely than prose can (state machine, reducer, schema, type shape), inline it within the relevant decision and note briefly that it came from a prototype. Trim to the decision-rich parts, not a working demo, just the important bits.

## Testing Decisions

A list of testing decisions that were made. Include:

- The seams the tests run at, as agreed with the user
- A description of what makes a good test (only test external behavior, not implementation details)
- Which modules will be tested
- Prior art for the tests (i.e. similar types of tests in the codebase)

## Out of Scope

A description of the things that are out of scope for this spec.

## Further Notes

Any further notes about the feature.

</spec-template>
