---
name: test-writing-principles
description: Principles for writing tests in any language and test framework - what a good test is, when to use a real dependency or a test double, setting up a missing test toolkit, and testing code that calls third-party services. Use when writing or changing tests, when a kind of test has no framework or helper set up yet, or when choosing between a real dependency and a mock, fake, or stub. Not for the test-first loop or choosing seams; the "tdd" skill owns those.
---

# Test Writing Principles

Each principle is one statement, followed by a good and a bad example. Check every test you write or change against every principle in "Good tests" and "Test doubles". Where the project's own testing rules are stricter, follow them.

## Test toolkit

Find the toolkit the project uses for the kind of test you are about to write (unit, integration, UI, end-to-end), so the new test follows it. One kind can have a toolkit while another has none. When that kind has no framework, or the test needs a helper that the toolkit lacks and a popular package provides, read `references/toolkit-setup.md` and follow it. Done when you can name the framework, its helpers, and the run command for that kind.

## Good tests

When you want longer examples in code, read `references/examples.md`.

**Interface**: Test through the public interface, and assert what a caller gets back or what an external service receives.
- Good: "user can check out with a valid cart" calls `checkout` and asserts the returned status.
- Bad: the test calls a private method, asserts a call between internal parts, or checks the database directly instead of reading the record back through the interface.

**Two imagined edits**: A test fails when the behaviour breaks, and passes when the internals change but every observable result stays the same.
- Good: a test that fails when the discount is applied twice, and passes after the discount code moves to another class.
- Bad: a test that still passes with a wrong value because its assertion is loose or checks data the test built itself. A test that fails on a rewrite that keeps every result.

**Expected values**: Take the expected value from a source independent of the code: a known literal, a worked example, or the spec.
- Good: `total([10, 5]) == 15`.
- Bad: `total(items) == items.sum()`, a snapshot derived the same way the code works, or a constant asserted equal to itself. Each passes by construction.

**Assertions**: Assert with the framework's helpers, which report the expected and the actual value, and stop the test as soon as setup or a precondition fails.
- Good: `assert_equal(want, got)`, and a failed setup ends the test with one clear failure.
- Bad: `if got != want: fail("wrong")`, or a test that runs on after its setup broke and reports a pile of follow-on failures.

**Errors**: Assert the error type or code that callers branch on.
- Good: the test asserts that the call raises `InsufficientFunds`.
- Bad: the test asserts the error message text, which breaks when the wording changes.

**Values that change on every run**: For generated IDs, timestamps, and similar values, assert the relations between them.
- Good: the returned ID equals the stored ID, and `created_at` falls after the test started.
- Bad: the test asserts an exact generated ID, so it breaks on the next run, or skips the value, so it goes unchecked.

**Time**: Move the state to "due" in the test, or control the clock, instead of waiting for real time.
- Good: the test sets the record's due date in the past and runs the job, or advances the framework's fake clock.
- Bad: the test sleeps, or waits for a real timer or schedule to fire.

**Names**: Name the test after the behaviour it checks.
- Good: "rejects a payout above the daily limit".
- Bad: "calls the limit checker".

**Secrets**: Tests, fixtures, and recorded responses hold placeholders only, and a key the test needs is generated when the test runs.
- Good: `api_key: "<API_KEY>"`, and an RSA key generated in test setup.
- Bad: a real API key, token, password, signed request, or private key in any test file.

**Cost**: When the only possible test is too costly or too brittle, write no test; run the closest executable check instead, and report which check you ran and why you wrote no test.
- Good: the only test would need production-only state, so you run a reproduction script and report it.
- Bad: a slow, brittle test with broad harness setup and large unrelated fixture churn, written only so the change has a test.

**Helpers**: Use widely adopted test packages instead of writing your own helpers.
- Good: shoulda-matchers for model validations in RSpec, factory_bot for test records.
- Bad: hand-written matchers, factories, or assertion helpers that a popular package already provides.

## Test doubles

**Reliability and cost**: Balance reliability against cost on every dependency. From most to least reliable: the real dependency, real data the test creates, a recording, a fake, a stub, a mock. Cost counts setup steps, services touched, run time, and upkeep.
- Good: the test runs the real database because a test database is cheap to start.
- Bad: a mock chosen because it was quicker to write, where the real dependency was cheap.

**When to use a double**: Use a double when building the real state costs too much: the dependency cannot produce the case, the setup spans many steps, or the data depends on other complex flows. This holds for databases, file systems, data, and functions alike.
- Good: the record a test needs only exists after a long multi-service flow, so the test stubs the function that loads it and starts from the right state.
- Bad: a test that replays a long, unrelated flow to build its starting data, or one that mocks a database that was cheap to use for real.

**Roles**: Give the dependency that creates the case's condition real data, and give a dependency that only sits on the path a double, so the test holds only what triggers the case.
- Good: a test of the overdraft rule creates a real account with a low balance and stubs the notification sender.
- Bad: every dependency is real, so the setup buries the trigger; or every dependency is doubled, so the test checks only the doubles.

**Placement**: Place the double by the kind of test. A unit test puts it directly below the unit. An integration test puts it as low as possible while the setup stays light. An end-to-end test keeps the main happy paths, and an error case that is hard to double moves to a lower-level test.
- Good: an integration test doubles only the HTTP client of a payment provider.
- Bad: a unit test that doubles two layers down, or an end-to-end test with a mock in the middle of the flow.

**What stays real**: Double only what sits below or outside the unit under test.
- Good: a double for the repository that a service class calls.
- Bad: a double of a private method, an internal collaborator, or public logic at the same level as the unit under test. The test then checks the double, not the code.

**Mock mechanism**: Use the one mocking mechanism the project already has, and keep mocking libraries out of production code.
- Good: the project generates its mocks, so the test uses the generated mock and the generator rebuilds it.
- Bad: a hand-written fake beside generated mocks, a generated mock edited by hand, or a mocking library imported by a production build.

**Interactions**: Assert the outcome, and assert calls only when the call is the behaviour, such as the request an external service receives.
- Good: the test asserts the email provider received one message for the new user.
- Bad: the test asserts how many times, or in what order, internal helpers were called.

**Isolation**: A test that should make no outside call fails when one leaves.
- Good: the HTTP layer in tests refuses any request without a recording or a double, and the test fails.
- Bad: a test that silently reaches the network.

**Design for doubles**: When the code under test builds its own dependency, or reaches a service through one generic call, read `references/design-for-doubles.md` before adding a double.

## Third-party services

When the code under test calls a service the project does not own, read `references/third-party.md` and follow it.

## Done

Run the tests that cover the change, then the project's full check (lint, the whole suite, code generation). Done when all of them pass and generated files show no diff.
