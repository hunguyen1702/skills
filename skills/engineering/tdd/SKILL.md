---
name: tdd
description: Test-driven development. Use when the user wants to build features or fix bugs test-first, mentions "red-green-refactor", or wants integration tests.
---

# Test-Driven Development

TDD is the red → green loop. This skill is the reference that makes that loop produce tests worth keeping: what a good test is, where tests go, the anti-patterns, and the rules of the loop. Every section applies on every cycle: consult them before and during the loop, not after.

When exploring the codebase, read `GLOSSARY.md` (if it exists) so test names and interface vocabulary match the project's domain language, and respect ADRs in the area you're touching.

## What a good test is

Tests verify behavior through public interfaces, not implementation details. Code can change entirely; tests shouldn't. A good test reads like a specification: "user can checkout with valid cart" tells you exactly what capability exists, and it survives refactors because it doesn't care about internal structure.

Judge every test you write, change, or keep against two imagined edits:

- **Break the behavior** (a wrong value, a skipped or doubled effect). A test that still passes proves nothing. The usual causes are a loose assertion, an expected value computed the way the code computes it, and an assertion on data the test built itself.
- **Change the internals** and keep every observable result. A test that fails is pinned to the implementation.

Keep a test that catches the first edit and survives the second; rewrite or delete the rest. What an external service receives is behavior; a call to an internal helper is not. Assert the error type callers branch on, not its message.

See [tests.md](tests.md) for examples and [mocking.md](mocking.md) for mocking guidelines.

## When a test costs too much

Prefer no new test over a bad test. Skip the new test when the only one available would need broad harness setup, brittle mocks, slow end-to-end infrastructure, production-only state, vague reproduction steps, or large fixture churn unrelated to the change. Verify with the closest executable check instead (a targeted script, a reproduction command, a focused integration check), and report which check you ran and why no test was written.

## Seams: where tests go

A **seam** is the public boundary you test at: the interface where you observe behavior without reaching inside. Tests live at seams, never against internals.

**Test only at pre-agreed seams.** Before writing any test, write down the seams under test and confirm them with the user. Seams a spec already records in its Testing Decisions count as confirmed. No test is written at an unconfirmed seam. You can't test everything, so agreeing the seams up front is how testing effort lands on the critical paths and complex logic instead of every edge case.

Ask: "What's the public interface, and which seams should we test?" Give each proposed seam a one-line note on what it catches and what it misses.

Choose seams this way: existing seams before new ones, the highest seam the tests can run at, and as few as possible (ideally one). A new seam goes at the highest point you can place it.

When the shape of that interface is itself in question (how deep the module is, where the seam belongs, what the interface should expose), call the Skill tool with "codebase-design" for the vocabulary. It is the shared source of the module, interface, depth, seam, adapter, leverage and locality terms, and it is a reference to consult, not a session to run.

## Anti-patterns

- **Implementation-coupled**: fails the "change the internals" edit. It mocks internal collaborators, tests private methods, or verifies through a side channel (querying the database instead of using the interface).
- **Tautological**: fails the "break the behavior" edit. The assertion recomputes the expected value the way the code does (`expect(add(a, b)).toBe(a + b)`, a snapshot derived by hand the same way, a constant asserted equal to itself), so it passes by construction and can never disagree with the code. Expected values must come from an independent source of truth: a known-good literal, a worked example, the spec.
- **Horizontal slicing**: writing all tests first, then all implementation. Bulk tests verify _imagined_ behavior: you test the _shape_ of things rather than user-facing behavior, the tests go insensitive to real changes, and you commit to test structure before understanding the implementation. Work in **vertical slices** instead: one test → one implementation → repeat, each test a **tracer bullet** that responds to what the last cycle taught you.

## Rules of the loop

- **Red before green.** Write the failing test first, then only enough code to pass it. Don't anticipate future tests or add speculative features.
- **Red for the right reason.** Run the new test before writing the code, and confirm it fails because the behavior is missing. When it passes, or fails on setup, an import, or a typo, fix the test first: a test that was never red for the right reason has not shown it can catch anything.
- **One slice at a time.** One seam, one test, one minimal implementation per cycle.
- **Refactoring is not part of the loop.** It belongs to the review stage (see the `code-review` skill), not the red → green implementation cycle.
