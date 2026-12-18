# Toolkit setup

Read this when a kind of test has no framework, or when a test needs a helper that the toolkit lacks and a popular package provides.

## Steps

1. Draft a proposal: the framework, the helper packages, what each one replaces in the tests, its adoption evidence, and the files and CI jobs the setup changes. Check adoption in the package registry (downloads, dependents, last release), with web search when you have it and the registry's site or CLI when you do not. Done when every package in the proposal has adoption evidence.
2. Ask the user to approve the proposal before you install or configure anything, because the setup changes dependencies and CI for the whole project. Show the proposal and ask: "Install this setup? Reply yes, or name what to change." Done when the user approves, changes, or declines it. When the user declines, stop and tell them which tests remain unwritten.
3. Install and configure what the user approved, and add one test that passes on it, which proves the setup runs. Done when the project's run command passes with that test.

## Principles

**Framework**: Choose the framework the stack's community treats as standard.
- Good: RSpec for Rails, `go test` with testify for Go, Jest for Node.js.
- Bad: a rarely used framework, or a test runner written by hand.

**Adoption**: Choose packages with broad use, many dependents, and recent releases.
- Good: a matcher library used by most projects on the stack and released this year.
- Bad: a package few people use, or one with no release in years, even when its API fits the case better.

**Scope**: Add only what the kind of test needs now, and follow the conventions of the toolkits the project already has.
- Good: a UI test setup that reuses the project's existing factories and CI job layout.
- Bad: a setup that also adds packages for tests nobody has asked for.
