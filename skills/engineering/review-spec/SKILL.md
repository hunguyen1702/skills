---
name: review-spec
description: Review a freshly written spec against the session that planned it - its decisions, its log, and the codebase - and fix what the spec misses or gets inconsistent, without reopening settled decisions. Use after a spec is published, or when the user asks to check a spec before breaking it into tickets. Not for reviewing code, a PR, or a plan still being shaped.
---

# Review Spec

Check that the spec carries the plan the user agreed, completely and consistently, before it is broken into tickets. The review fixes the spec; it never changes a settled decision. When a settled decision and the spec disagree, the spec is wrong.

## 1. Gather the inputs

Find the spec (the issue or file just published, or the one the user names) and the record of the planning session behind it: the session log, a checkpoint issue, or the parent issue. Done when you hold the spec reference and every planning record that exists, or know there is none; then the review runs on the spec and the repo alone.

## 2. Run the review

Dispatch subagents with a fresh context window, so the review is not anchored on the conversation that wrote the spec. Run them on the most capable model available, since the review must catch what the writer missed. Give each the spec reference, the planning records, and the checks of its group, and nothing from the conversation. That includes your own view of the spec: the decisions you think it misstates, the files you suspect it misses, the risks you see. A reviewer told where to look finds less elsewhere, and one handed a suspicion tends to confirm it.

Run one subagent per group below, in parallel. Never merge two groups into one subagent: a subagent holding many checks spreads its attention and drops some without anyone noticing. When many subagents compete for your capacity, run them one after another, still one per group. When you cannot start subagents, run the groups yourself one at a time, reading only the spec, the records, and the repo.

1. **Against the records**:
   - **Coverage**: every decision the planning records settle appears in the spec, in the section it belongs to, with the reason an implementer needs; every decision left to implementation appears in that list; the scope items ruled out appear under Out of Scope.
   - **Consistency with the records**: the spec agrees with the planning records and with itself.
2. **Against the repo**: the spec agrees with the code it names (every path, module, and command it relies on exists and does what the spec assumes, and nothing it must change is left out), with `GLOSSARY.md` terms, and with ADRs in the area it touches.
3. **Contracts**:
   - **Shared parts**: list the parts of the work the spec describes, then everything more than one of them relies on (data, interfaces, code layout, module boundaries). Each has an owner and a settled contract in the spec, with every element the "design-contracts" skill lists.
   - **Settle-now gaps**: no decision the spec leaves open, or leaves unstated, is a settle-now decision as "design-contracts" defines it.
4. **Verifiable**: each user story and acceptance criterion can be checked by a test or a demo.

Each finding names the spec section, what is missing or inconsistent, its evidence (a record entry, a glossary term, an ADR, a code path), and the proposed fix. Done when every check has run on the whole spec and each one has findings or an explicit "nothing found".

## 3. Fix the spec

Present the findings to the user, grouped by check. Sort each into one of three kinds:

- **Spec fix**: the spec misses or misstates what was settled. Propose the edit.
- **New decision**: the plan never settled it, and it is a settle-now decision. Ask it in the grilling question format, with your recommended answer.
- **Problem with a settled decision**: a check shows a settled decision clashing with an ADR or the code. Keep the decision in the spec and record the problem under the spec's Further Notes, for implementation to handle.

Apply the fixes the user approves to the published spec. Done when every finding is fixed, settled by the user, or dismissed by the user.
