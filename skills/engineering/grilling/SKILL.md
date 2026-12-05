---
name: grilling
description: Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases.
---

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask from the frontier in one round: number each question and give your recommended answer. Then wait for the user's answers before the next round.

## Size a round by the effort to answer

Judge each frontier question by the effort the user needs to answer it:

- **Light**: narrow scope, options whose consequences are plain, answerable on sight.
- **Heavy**: the user must take in context before choosing, or the consequences of the options are not obvious.

A round holds either several light questions, or one heavy question (two when they are unrelated). Never bury a heavy question among light ones. The rest of the frontier waits for the next round.

## Write each question so it stands alone

The user sees only the question, not the files you read, the sub-agent reports, or the reasoning behind your options. Put into the question everything from this session that the decision rests on: the facts found, what the code does today, and why each option leads where it does. Leave out general knowledge an engineer in the field already has. The test: could the user choose without reading what you read? If not, the question is missing context.

A fact that an option rests on carries its source (a file, a doc, a run). A fact you inferred and did not check says so in the question.

Format a round like so:

```
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>
```

Each question number is used once in a session. A question reopened, or asked again with new options, takes a new number and names the one it replaces.

## Reshape the tree

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round, not this one.

New input reshapes the tree the same way. At any point, even in reply to your final summary, the user may add information, add a goal or requirement, or change a decision already settled. Fold it into the tree: add the decisions it raises, reopen or drop the settled ones it touches, recompute the frontier, and keep grilling. Apply it directly only when it changes wording and not meaning, or when the user asks to wrap up now.

## Facts are yours, decisions are the user's

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment (filesystem, tools, etc.), dispatch a sub-agent with a fresh context window to find it; don't ask the user for anything you could look up yourself. Don't block on it: a running exploration is an unsettled prerequisite, so only the questions downstream of it wait for the sub-agent to report; ask the rest of the frontier now. A fact that arrives while a round is waiting goes into the next round, not into the one already asked. Without sub-agents, look the fact up yourself before asking the questions that depend on it.

The _decisions_ are the user's: put each to them and wait.

## Done

The session is done when the frontier is empty: every branch of the design tree visited, nothing left silently assumed. Do not act on it until the user confirms you have reached a shared understanding; a reply that reshapes the tree is not that confirmation.
