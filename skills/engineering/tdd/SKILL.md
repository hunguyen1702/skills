---
name: tdd
description: Test-driven development. Use when the user wants to build features or fix bugs test-first, or mentions "red-green-refactor". Not for judging test quality or choosing test doubles outside the loop; the "test-writing-principles" skill owns those.
---

# Test-Driven Development

TDD is the red → green loop. This skill holds where tests go, the horizontal-slicing anti-pattern, and the rules of the loop; the "test-writing-principles" skill holds what makes each test worth keeping. Every section applies on every cycle: consult them before and during the loop, not after.

When exploring the codebase, read `GLOSSARY.md` (if it exists) so test names and interface vocabulary match the project's domain language, and respect ADRs in the area you're touching.

## Test principles

Load the "test-writing-principles" skill and check every test in the loop against its principles.

## Seams: where tests go

A **seam** is the public boundary you test at: the interface where you observe behavior without reaching inside. Tests live at seams, never against internals.

**Test only at pre-agreed seams.** Before writing any test, write down the seams under test and confirm them with the user. Seams a spec already records in its Testing Decisions count as confirmed. No test is written at an unconfirmed seam. You can't test everything, so agreeing the seams up front is how testing effort lands on the critical paths and complex logic instead of every edge case.

Ask: "What's the public interface, and which seams should we test?" Give each proposed seam a one-line note on what it catches and what it misses.

Choose seams this way: existing seams before new ones, the highest seam the tests can run at, and as few as possible (ideally one). A new seam goes at the highest point you can place it.

When the shape of that interface is itself in question (how deep the module is, where the seam belongs, what the interface should expose), call the Skill tool with "codebase-design" for the vocabulary. It is the shared source of the module, interface, depth, seam, adapter, leverage and locality terms, and it is a reference to consult, not a session to run.

## Anti-pattern: horizontal slicing

Horizontal slicing means writing all tests first, then all implementation. Bulk tests verify _imagined_ behavior: you test the _shape_ of things rather than user-facing behavior, the tests go insensitive to real changes, and you commit to test structure before understanding the implementation. Work in **vertical slices** instead: one test → one implementation → repeat, each test a **tracer bullet** that responds to what the last cycle taught you.

## Rules of the loop

- **Red before green.** Write the failing test first, then only enough code to pass it. Don't anticipate future tests or add speculative features.
- **Red for the right reason.** Run the new test before writing the code, and confirm it fails because the behavior is missing. When it passes, or fails on setup, an import, or a typo, fix the test first: a test that was never red for the right reason has not shown it can catch anything.
- **One slice at a time.** One seam, one test, one minimal implementation per cycle.
- **Refactoring is not part of the loop.** It belongs to the review stage (see the `code-review` skill), not the red → green implementation cycle.
