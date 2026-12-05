---
name: to-spec
description: "Turn the current conversation into a spec and publish it to the project issue tracker: synthesis of what you've already discussed, asking only for testing seams the discussion left unagreed. Use when the user asks for a spec from the discussion, or when a planning skill hands its converged plan over. Not for planning that is still open, or for breaking a spec into tickets."
---

This skill takes the current conversation context and codebase understanding and produces a spec. Synthesize what you already know instead of interviewing the user; the one question allowed is the testing seams in step 2.

The issue tracker and triage label vocabulary should have been provided to you. If not, tell the user to run the "setup-hungnguyen-skills" skill.

## Process

1. Gather every decision the session settled, from everything it holds: the messages exchanged, the files and issues read, the journal log (its Decisions and Key Findings, not only any short index of them), and the parent issue the work belongs to. Where a decision was later replaced, keep only the latest. Explore the repo to understand the current state of the codebase, if you haven't already. Use the project's domain glossary vocabulary throughout the spec, and respect any ADRs in the area you're touching. Done when you hold one list of the settled decisions, each with its reason.

2. Settle the seams the tests will run at, because "tdd" treats the seams in the spec as agreed and does not ask during implementation. When the session already agreed them, use those as they are. Otherwise propose them as the "tdd" skill says to choose them, and confirm them with the user in one question. Done when every seam in the spec is one the user agreed.

3. Write the spec using the template below. Before publishing, check it against the list from step 1: every decision appears in the section it belongs to, and no part of the spec contradicts a decision or another part. Fix what the check finds. Then publish it to the project issue tracker as its own issue, a sub-issue of the parent issue when you were given one, and apply the `ready-for-agent` triage label - no need for additional triage. Done when the spec is published and every decision on the list is in it.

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
- What more than one part of the work relies on (data, interfaces, code layout, module boundaries): its owner, its failure semantics, and what each caller can count on afterwards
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
