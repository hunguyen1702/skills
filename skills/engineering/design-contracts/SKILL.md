---
name: design-contracts
description: Vocabulary for settling contracts while planning work - what a module guarantees and how it fails, which module owns each domain invariant, the classes of bad case, which decisions to settle now versus leave to implementation, and when contracts count as settled. Use when a plan or spec must fix the behaviour of something more than one part of the planned work relies on, or decide which planning questions to settle now. Not for changes inside one module, refactoring, or judging a module's shape.
---

# Design Contracts

A plan settles the contracts that separately built parts of the planned work rely on, and leaves every other design decision to implementation. A **part** is an outcome or ticket of the plan being shaped now, never a later phase or a future plan. This builds on the vocabulary of the "codebase-design" skill: **module**, **interface**, **seam**, **adapter**, **depth**. A contract only makes sense once you know where its seam sits, so load the "codebase-design" skill whenever the module or seam in question is still unclear.

## Glossary

Use these terms exactly, alongside the codebase-design terms.

**Contract**: the behavioural part of a module's **interface**: what callers must do, what the module guarantees, and what callers see when it fails. Part of the interface, not a second thing beside it. _Avoid_: API contract, schema (both name only the type-level surface).

**Precondition**: an obligation a caller must meet before calling. Every precondition adds to what each caller must learn, so it makes the module shallower. Keep preconditions few and weak.

**Postcondition**: what the module guarantees after a successful call, observable through the interface. Make postconditions strong.

**Invariant**: a property that holds whenever a caller can observe the module. A contract holds only invariants a caller can observe through the interface. Invariants about internal state (the order of a private list) belong to the implementation: assert them in code, and keep them out of the contract and the spec.

**Domain invariant**: a business rule from the project glossary ("a balance is never negative"). A contract invariant is one module's promise to uphold a domain invariant.

**Owner**: the one module that upholds a given domain invariant. Every other module relies on the owner and does not check the rule again. A rule that applies to only some callers (a limit on ATM withdrawals only) is owned by the module for those callers, not pushed into the shared module behind a flag.

**Failure semantics**: what a caller sees when a call fails, and what state is left: nothing changed, partly applied, or safe to retry.

## Classes of bad case

Each way a call can go wrong falls in exactly one class:

- **Untrusted input** (from users or external systems): the module validates it and rejects it through its failure semantics.
- **Expected business failure** (insufficient funds): a normal result the module returns, part of its failure semantics.
- **Caller programming error** (an internal caller passes a negative amount): the only true precondition. Assert it in code; it rarely earns a line in the spec.

Most cases land in the first two classes, which keeps preconditions few.

## Settle now or leave

**Settle-now decision**: a decision whose wrong answer, found during implementation, would force rework outside the module being built, or change what a user or another part was promised. Planning settles it, whether it is about business rules or technical design.

**Leavable decision**: a decision whose wrong answer the implementer can fix inside one module, without changing anything another part or a user relies on. TDD and refactoring settle it.

**Enforcement** of an owned invariant is a settle-now decision only when the mechanism is expensive to reverse (a database constraint, a transaction boundary). The other mechanisms (types, encapsulation, assertions, tests) are leavable.

## Settled contracts

**Settled contract**: a contract whose elements are all agreed, each either decided or explicitly left to implementation. It is written in prose, without code, so a spec can carry it. Its elements:

- What is shared (data, an interface, a layout, a boundary), its owner, and the parts that rely on it.
- Its guarantees: postconditions and observable invariants.
- Its failure semantics.
- The owner of each domain invariant it touches, and how the owner enforces it.
- The decisions left to implementation.

**Contracts settled**: the state of a plan in which no part forces its implementer to decide a contract that another part also relies on. Everything more than one part relies on (data, an interface, the code layout, a module boundary) has a settled contract. What only one part uses needs none, because its implementer can change it without touching another part.

## Rejected framings

- **A contract as a long precondition list** (classic Design by Contract): pushes checks onto every caller and makes the module shallow. Let the module handle the case and report it through failure semantics.
- **Contract-first as writing an interface type or port first**: a contract is agreed behaviour, and a plain function has one too. A port still needs two adapters to be a real seam.
- **Internal invariants in the contract**: leads tests to verify past the interface.
- **Settling every contract up front**: horizontal slicing moved into design. Settle only what parts share.
- **Settling for later phases**: "a later phase may reuse it" does not make a contract shared. Only parts of the plan being shaped count.
