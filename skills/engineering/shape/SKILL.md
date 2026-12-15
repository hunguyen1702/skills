---
name: shape
description: Frame a request wide, then route it to a roadmap of phases or a single spec; or resume a plan from its checkpoint, phase, or blocker issue.
argument-hint: "<request | phase, checkpoint, or blocker issue>"
disable-model-invocation: true
---

# Shape

Find out what the work is before deciding how to plan it. Shape frames the request, then hands it to the skill that plans at the right size: "roadmap-breakdown" for work too large for one spec, "spec-design" for work one spec can carry. Load the "grilling" skill and run its rounds, and load the "domain-modeling" skill so terms and ADRs are captured as they settle. Load the "journal" skill so the session is logged.

The issue tracker and its labels should have been provided to you. If not, tell the user to run the "setup-hungnguyen-skills" skill and stop.

## Start

- Given a request, start at Frame.
- Given a `plan:phase` ticket, load the "checkpoint" skill and resume from the phase's latest open checkpoint. With no checkpoint yet, check that every phase it depends on is done, then load the "spec-design" skill: the phase's boundary and acceptance evidence are its frame.
- Given a checkpoint or blocker issue, load the "checkpoint" skill and resume.
- Given any other issue, treat its body as the request.

## Glossary

**Problem**: what goes wrong today, for whom, in the user's words.

**Goal**: the outcome that marks success, with criteria a test or demo can check. _Avoid_: destination.

**Outcome**: a result that can be reviewed, tested, and merged on its own without breaking the other outcomes.

**Scope**: what the goal needs (in), what it does not (out), and what waits for later work (deferred). Out and deferred may be empty.

**Frame**: the decisions that say what the work is, not how to do it: problem, goal with acceptance criteria, scope, and every outcome the request implies.

**Fog**: an area you know must be decided but cannot yet phrase, because the question's wording changes with the answer to an open question. Test: if writing the question forces you to assume an answer still open, it is fog. Writing it as a question anyway settles that answer silently.

**Blocker**: an open question that needs work outside the round: research outside this repo, a prototype, or a task. The "checkpoint" skill creates and resolves it.

## Frame

Grill problem, goal, scope, and outcomes, wide first, whatever the request's wording (migrate, rewrite) suggests. A design question that comes up here waits for the planning skill; note it in the journal's Open Questions. When the request already states problem, goal, and scope, confirm them in one round instead of asking again.

Compare the codebase with the goal: what exists and can be reused, what must change, what is new, and what conflicts with an ADR. Check early any fact that decides whether the goal is feasible.

The frame is settled when every acceptance criterion can be checked, every scope item raised is placed, every outcome has a name, and the latest answers revealed no new outcome or scope item.

## Route

Route as soon as the frame shows the size of the work; a roadmap does not need every outcome named first. Propose a route in the grilling question format, with what follows from each option, and let the user choose. Recommend **roadmap** when at least one signal holds:

1. The outcomes split into groups that can each be verified alone, and together they would not fit one session of about 100K tokens to plan and spec.
2. The request builds or remakes a whole product, app, or service (new app, migrate, rewrite, redesign, "2.0").
3. The gap touches three or more services, apps, or feature areas.
4. You cannot write 2 to 5 acceptance criteria for the whole request.

Recommend **spec** otherwise. Then load the chosen skill, "roadmap-breakdown" or "spec-design", and carry the frame into it.

## Every round

After each user answer, before you ask, research, or run anything else:

- Record what the answers settled in the journal log, by the journal skill's rules, and move each settled item out of its Open Questions.
- Tag every open question as answerable now, waiting on a running lookup, blocked by a named question or blocker, or fog.
- Pick the next move: ask the next round when a question is answerable now; when the round raised a prototype or task blocker, or the user stops or hands off, load the "checkpoint" skill to save; when every open question is blocked, save a checkpoint, give the user the command for each blocker, and end the session.

The planning skill you hand off to keeps this rule for its own rounds.
