---
name: shape
description: Frame a request wide, then route it to a roadmap of phases or a single spec; or resume a plan from its phase or checkpoint issue.
argument-hint: "<request | phase or checkpoint issue>"
disable-model-invocation: true
---

# Shape

Find out what the work is before deciding how to plan it. Shape frames the request, then hands it to the skill that plans at the right size: "roadmap-breakdown" for work too large for one spec, "spec-design" for work one spec can carry. Load the "grilling" skill and run its rounds, and load the "domain-modeling" skill so terms and ADRs are captured as they settle.

The issue tracker and its labels should have been provided to you. If not, tell the user to run the "setup-hungnguyen-skills" skill and stop.

## Start

- Given a request, start at Frame.
- Given a `plan:phase` ticket, resume from the phase's checkpoint when it has one. With no checkpoint, check that every phase it depends on is done, then load the "spec-design" skill: the phase's boundary and acceptance evidence are its frame.
- Given a checkpoint issue, resume from it: read its body and the answers of the blocker tickets it links, tell the user which blockers are still open, then load the skill its `checkpoint:` label names, carrying the body as the session's starting state.
- Given any other issue, treat its body as the request.

## Glossary

**Problem**: what goes wrong today, for whom, in the user's words.

**Goal**: the outcome that marks success, with criteria a test or demo can check. _Avoid_: destination.

**Outcome**: a result that can be reviewed, tested, and merged on its own without breaking the other outcomes.

**Scope**: what the goal needs (in), what it does not (out), and what waits for later work (deferred). Out and deferred may be empty.

**Frame**: the decisions that say what the work is, not how to do it: problem, goal with acceptance criteria, scope, and every outcome the request implies.

**Fog**: an area you know must be decided but cannot yet phrase, because the question's wording changes with the answer to an open question. Test: if writing the question forces you to assume an answer still open, it is fog. Writing it as a question anyway settles that answer silently.

**Blocker**: an open question that needs work outside the round: research outside this repo, a prototype, or a task. See Blockers.

## Frame

Grill problem, goal, scope, and outcomes, wide first, whatever the request's wording (migrate, rewrite) suggests. A design question that comes up here waits for the planning skill. When the request already states problem, goal, and scope, confirm them in one round instead of asking again.

Compare the codebase with the goal: what exists and can be reused, what must change, what is new, and what conflicts with an ADR. Check early any fact that decides whether the goal is feasible.

The frame is settled when every acceptance criterion can be checked, every scope item raised is placed, every outcome has a name, and the latest answers revealed no new outcome or scope item.

## Greenfield repo

When comparing the codebase with the goal shows a code repo with no dev foundation at all — no version pin, lint, tests, CI, or agent instructions — finish the frame, then load the "bootstrap-repo" skill and complete it before routing. Its research runs in this session, not as a blocker ticket.

## Route

Route as soon as the frame shows the size of the work; a roadmap does not need every outcome named first. Propose a route in the grilling question format, with what follows from each option, and let the user choose. Recommend **roadmap** when at least one signal holds:

1. The outcomes split into groups that can each be verified alone, and together they would not fit one session of about 100K tokens to plan and spec.
2. The request builds or remakes a whole product, app, or service (new app, migrate, rewrite, redesign, "2.0").
3. The gap touches three or more services, apps, or feature areas.
4. You cannot write 2 to 5 acceptance criteria for the whole request.

Recommend **spec** otherwise. Then load the chosen skill, "roadmap-breakdown" or "spec-design", and carry the frame into it.

## Every round

After each user answer, before you ask, research, or run anything else:

- Tag every open question as answerable now, waiting on a running lookup, blocked by a named question or blocker, or fog.
- Pick the next move: ask the next round when a question is answerable now; when the round raised a blocker, propose its ticket as Blockers says; when every open question is blocked, tell the user what each waits on and end the session.

The planning skill you hand off to keeps this rule and Blockers for its own rounds.

## Blockers

A fact inside this repo is not a blocker: a sub-agent looks it up during the round. For any other blocker, propose a ticket to the user, naming its type, the question, and why the plan waits on it. Create it only when the user agrees. Pick the type by what resolves it:

- **Research** (agent alone): a fact that lives outside this repo, in docs, third-party APIs, or other knowledge bases. Resolved with the "scout" skill.
- **Prototype** (with the user): a question only building something can answer, such as whether a state model holds, how a UI should look, or whether a library fits. Resolved with the "probe" skill.
- **Task** (agent alone, or a checklist for the user): work that must happen before a decision can be made, with nothing to decide, such as provisioning access or moving data so its shape can be seen. Resolved when the work is done; the answer records what was done and the facts later decisions need.

The ticket's body holds the question, why the plan waits on it, and what a finished answer looks like. Make it a sub-issue of the phase ticket when shaping a phase; otherwise it stands alone. Link it from the question in the session log's Open Questions.

After creating it, suggest the user resolve it in its own session and come back to this plan with the answer. Add that, if they will not continue soon, the "checkpoint" skill saves the plan to the tracker. Keep planning the questions the blocker does not block. When the answer arrives, bring the questions it blocked into the next round.

## Logging the session

Log the session by [PLANNING-LOG.md](../shape/PLANNING-LOG.md).