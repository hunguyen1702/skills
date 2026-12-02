---
name: shape
description: Shape a request or a plan issue into agreed decisions. It frames the work, sizes it, then takes the quick-change, spec, or roadmap branch, and keeps the plan in an issue so a new session can resume.
argument-hint: "<request | plan, phase, or blocker issue>"
disable-model-invocation: true
---

# Shape

Turn a request into decisions the user has agreed, sized to the work: a quick change, a spec, or a roadmap of phases. Load the "grilling" skill and run its rounds, and load the "domain-modeling" skill so terms and ADRs are captured as they settle. This skill adds where to aim the questions, how to size the plan, how to log it, and when planning is done. Business and technical questions share one design tree.

The issue tracker and its labels should have been provided to you. If not, tell the user to run the "setup-hungnguyen-skills" skill and stop.

## Start

Given a request, load the "journal" skill and start at Frame.

Given an issue, read it and its labels, then follow the row for its label. When the label is none of these, treat the issue body as the request.

| Label | Do |
|---|---|
| `plan` | Resume from its checkpoint. Read `references/checkpoint.md`. |
| `plan:roadmap` | Shape the first phase that is not refined and has no open blocker. Read `references/roadmap.md`. |
| `plan:phase` | Shape that phase, choosing only the spec or quick-change branch at Size. Read `references/roadmap.md`. |
| `plan:scout`, `plan:probe` | Resolve the blocker. Read `references/checkpoint.md`. |

## Glossary

**Problem**: what goes wrong today, for whom, in the user's words.

**Goal**: the outcome that marks success, with criteria a test or demo can check. _Avoid_: destination.

**Outcome**: a result that can be reviewed, tested, and merged on its own without breaking the other outcomes.

**Scope**: what the goal needs (in), what it does not (out), and what waits for later work (deferred). Out and deferred may be empty.

**Frame**: the decisions that say what the work is, not how to do it: problem, goal with acceptance criteria, scope, and every outcome the request implies.

**Decision**: an answer the user settled. A fact is not a decision: find facts yourself.

**Blocked question**: an open question whose wording holds for every possible answer to the question it depends on. Only its answer waits.

**Fog**: an area you know must be decided but cannot yet phrase, because the question's wording changes with the answer to an open question. Test: if writing the question forces you to assume an answer still open, it is fog. Writing it as a question anyway settles that answer silently.

**Blocker**: an open question that needs work outside this session: a heavy scout or a probe. It becomes a ticket (see Research).

## Frame

Grill problem, goal, scope, and outcomes first. Ask the first round wide, whatever the request's wording (migrate, rewrite) suggests, and settle no seam, adapter, or interface yet. When the request already states problem, goal, and scope, confirm them in one round instead of asking again.

The frame is settled when all of these hold:

- Every acceptance criterion can be checked.
- Every scope item raised is placed in, out, or deferred.
- Every outcome has a name.
- The latest answers revealed no new outcome or scope item.

Check a technical fact early when it decides whether the goal is feasible. Compare the codebase with the goal: what exists and can be reused, what must change, what is new, and what conflicts with an ADR. Use a subagent for the survey, or survey yourself when you cannot start one.

## Research

Scout and probe follow one rule at every step, so research results never flood this session.

- Quick lookups (read a few files, grep the repo) go to a subagent with a fresh context window. It writes its notes to a file and returns only the answer, its confidence, and the file path. Open the file only when a decision needs the detail. Without subagents, do the lookup inline and keep only the answer.
- A heavy scout (many sources outside the repo) or a probe (run code, or the user must try something) becomes a blocker ticket. Read `references/checkpoint.md` for how. When the user agrees to one, or asks you to run it ("probe it", "scout this"), create the ticket in this session and leave the work itself to the session that resolves the blocker. That session runs it with a clean context, and this plan keeps one record of what waits on it. Then close the round.

## Size

Run when the frame is settled, and again whenever a new outcome or scope item appears. Never size on the number of grilling rounds.

Propose a branch in the grilling question format, with what follows from each option, and let the user choose. Recommend **roadmap** when at least one signal holds:

1. The outcomes split into two or more phases by the phase-boundary rule below.
2. The request builds or remakes a whole product, app, or service (new app, migrate, rewrite, redesign, "2.0").
3. The gap touches three or more services, apps, or feature areas.
4. You cannot write 2 to 5 acceptance criteria for the whole request.

Recommend **quick** when there is one outcome, no change to a seam that several modules use, and no decision still waits on the user. Recommend **spec** otherwise. Do not count outcomes: a spec with two outcomes is normal.

**Phase-boundary rule**: Group the outcomes into phases by the decisions they still need:

- Outcomes that need the same unsettled decision go in one phase.
- A decision most phases need goes to a foundation phase that blocks them.
- Split two groups only when each can be verified on its own.
- A phase is final when any further split would cut an unsettled decision across two phases, or leave a part that cannot be verified alone.

Then follow the chosen branch:

- **quick**: read `../quick-change/SKILL.md` and follow it in this session, with the frame's acceptance criteria as its criteria. It is user-invoked, so read the file instead of loading it as a skill.
- **spec**: read `references/spec.md`.
- **roadmap**: read `references/roadmap.md`.

When the issue is a `plan:phase` ticket, offer only quick and spec.

## Close every round

After each user answer, and after you create a blocker, close the round before you ask, research, or run anything else. The rules below sit apart from the questions, so a long session drops them unless each round ends here. Done when every item holds:

1. The journal log records the answers, and each settled item has moved out of Open Questions.
2. On the spec branch, the log's Decision Map shows every decision settled so far (see `references/spec.md`).
3. Every open question is tagged as answerable now, blocked by a named question or blocker, or fog.
4. You have picked the next move from the frontier:
   - At least one question is answerable now: ask the next round.
   - Every open question is blocked: checkpoint, give the user the command for each open blocker (`/shape <blocker>`), and end the session.
   - The branch's convergence conditions hold: run the convergence round.

## Checkpoint

Create the plan issue at the first checkpoint, and rewrite it at each later one. A checkpoint is due when the frontier holds only blocked questions, when a branch ends, and when the user stops early. When shaping a phase, the phase ticket is the plan issue: rewrite its checkpoint sections and keep its boundary and acceptance evidence. Read `references/checkpoint.md` for the body and the rules.
