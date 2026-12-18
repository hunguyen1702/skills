# Third-party services

Read this when the code under test calls a service the project does not own. The principles in `SKILL.md` still apply; these add what only third-party calls need.

## Steps

1. Find how the project records calls to this service for tests, so new tests reuse it. Done when you know the recording tool, where recordings live, and the command that records them, or know that none exists.
2. When none exists, research what the service offers for testing and draft a plan to record from it: the environment, the accounts or credentials it needs, the recording tool, and the cost to set up and keep running. Ask the user to approve the plan before you set anything up, because recording calls a real service. Done when the user approves, changes, or declines it.
3. When the plan costs too much, or the user declines it, use doubles that follow the service's contract instead.

## Principles

**Recorded first**: Record a case once from the real service and replay it, when the service can produce that case at low cost; use a double for a case it cannot produce.
- Good: a "duplicate order" response recorded after the test creates the first order.
- Bad: a hand-built double for a case one recorded call answers, or no test for a timeout because the service cannot produce one.

**Contract**: A double follows the service's contract and names the source of its shape; a recording is never written by hand.
- Good: a stub of a 5xx response copied from the service's API reference, with the link beside it.
- Bad: a double with a guessed shape, or a recording file edited to fake a case.

**Replay by default**: Tests replay recordings and never reach the service. A test fails when its recording is missing, when a request matches no recorded interaction, or when a recorded interaction is never replayed.
- Good: a missing recording fails at setup, before any request.
- Bad: a missing recording that falls through to a live call, or unused interactions left in a recording.

**Matcher**: Match requests on what decides the answer, and require volatile values (request IDs, nonces, idempotency keys) to be present without comparing them.
- Good: the matcher compares method, path, and the body fields that matter.
- Bad: a matcher on timestamps or random IDs, which breaks on every re-record; or on the path alone, which hides a wrong body.

**Where recording runs**: Record only from an environment set aside for testing, through one command that refuses to run in CI. CI only replays.
- Good: the record command checks the environment and refuses unless it is declared for testing.
- Bad: a recording made during a CI run, or against an environment that serves real users.

**Scrubbing**: Scrub secrets before the recording is written, and fail without writing a file when a secret survives.
- Good: the recorder replaces credentials with placeholders, drops other request headers, and swaps real account IDs for stable fakes.
- Bad: scrubbing by hand after recording, or after the file is committed.

**One recording per scenario**: Give each scenario its own recording, re-recorded by one command.
- Good: `checkout_success` and `checkout_duplicate` each have their own file.
- Bad: one recording shared by several scenarios, so re-recording one breaks the others.

**Test data**: Create the data a case needs before the recorded call, and name it with a prefix that marks it as test data.
- Good: the test creates `test-vault-1` and then records the call that reads it.
- Bad: a test that depends on whatever data the environment happens to hold.

**Client tests**: The unit tests of the client that wraps the service use recordings.
- Good: the client's tests replay recordings, which proves the recording path works.
- Bad: client tests on hand-built doubles only, so a broken recorder goes unnoticed.
