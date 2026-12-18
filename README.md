# hungnguyen-skills

The skills I use in daily work, mostly for software engineering. Built for Claude Code, Codex, and Pi; other agents may load them, but are not tested.

## Install

All three agents install from a local clone. Replace `<path>` with the clone's absolute path.

Claude Code:

```bash
claude plugin marketplace add <path>
claude plugin install hungnguyen-skills@hungnguyen-skills
```

Codex:

```bash
codex plugin marketplace add <path>
codex plugin add hungnguyen-skills@hungnguyen-skills
```

Pi:

```bash
pi install <path>
```

Pi loads `skills/` and the `extensions/` that stand in for the Claude Code hooks. It reads the clone directly, so run `/reload` after pulling.

Claude Code and Codex cache the plugin by version. After pulling a new version, run `claude plugin update hungnguyen-skills@hungnguyen-skills` for Claude Code, and reinstall with `codex plugin add` for Codex.

## Skills

Skills live in `skills/<category>/<skill>/`. Claude Code and Codex find them through the `skills` paths in `.claude-plugin/plugin.json`, so a new category needs a new path there. Pi finds them on its own.

### Agent

Build, edit, and evaluate skills, and write agent instructions.

- [`skill-cook`](skills/agent/skill-cook/SKILL.md): create a new skill for Claude Code, Codex, Pi, or any mix, from scaffold to validation. User-invoked.
- [`skill-copycat`](skills/agent/skill-copycat/SKILL.md): steal the distinctive techniques from skills or articles into one digest grouped by source and scope, as context for the session. User-invoked.
- [`skill-taste`](skills/agent/skill-taste/SKILL.md): edit, improve, and evaluate an existing skill, including output evals and trigger evals on Claude Code and Codex (Pi skills too, without trigger evals). User-invoked.
- [`skill-writing`](skills/agent/skill-writing/SKILL.md): rules for writing a skill's description, body, and references so it runs predictably on Claude Code, Codex, and Pi. Loaded by `skill-cook` and `skill-taste`, and on its own when you edit a skill.
- [`write-agent-instructions`](skills/agent/write-agent-instructions/SKILL.md): write or revamp a repo's `AGENTS.md` or `CLAUDE.md`, keeping only undiscoverable rules, moving task-specific ones to `docs/agents/`, and adding a gitignored local rules file. Also loads on its own when an agent adds a rule to these files.

### Engineering

Research, plan, verify, and ship code changes.

- [`auto-implement`](skills/engineering/auto-implement/SKILL.md): build one ticket as `implement` does, then loop `code-review` and `handle-code-review-findings` until a round leaves nothing to fix (1 round by default, `--max-rounds N` to change, with a fresh subagent checking the last round's unreviewed fixes), working by Lauren Tan's "Never block on the human" principle (copied, MIT) and stopping to ask you when a fix would change a settled decision, contract, or scope; unless a finding was escalated it pushes and opens a PR ready for review that closes the ticket on merge, and reports in chat the findings the last round left open. Owns `REVIEW-LOOP.md` and `NEVER-BLOCK-ON-THE-HUMAN.md`, which it shares with `auto-implement-spec`. User-invoked.
- [`auto-implement-spec`](skills/engineering/auto-implement-spec/SKILL.md): build a whole spec as `implement-spec` does, by the same "Never block on the human" principle. By default it builds and merges every ticket first, then runs one review loop over the whole integration branch; with `--strict` (or when you ask in words) each ticket runs through its own review loop before it merges, and a ticket that needs you pauses with the tickets it blocks while the rest carry on. Unless a finding was escalated it opens one PR ready for review that closes the spec on merge, and reports in chat the findings the last round left open. User-invoked.
- [`codebase-design`](skills/engineering/codebase-design/SKILL.md): shared vocabulary for designing deep modules (module, interface, seam, adapter, depth, leverage, locality), with references on deepening a cluster of modules and comparing alternative interfaces in parallel. Copied from mattpocock/skills (MIT).
- [`bootstrap-repo`](skills/engineering/bootstrap-repo/SKILL.md): set up the dev foundation of a greenfield code repo — version manager (mise first), language version, lint and format, test runner, CI, secret scanning, pre-commit hooks, and agent instructions — through a `grilling` interview, parallel sourced research, and a plan you approve; verifies the setup by running every gate. Loaded by `shape` when framing reveals a repo with no setup, or on its own. Application libraries (auth, database, UI) stay with the spec.
- [`checkpoint`](skills/engineering/checkpoint/SKILL.md): save a planning session into the plan's one checkpoint issue, labelled by the running skill and rewritten on each save, for when the plan must move to another person or machine; on one machine, `journal` and `handoff` carry it. `shape` resumes a plan from it. User-invoked.
- [`code-review`](skills/engineering/code-review/SKILL.md): review the changes since a fixed point on four axes, one subagent per axis with a neutral brief that carries none of the caller's opinions, Standards (the repo's documented standards plus a baseline of Fowler code smells and lean checks), Spec (the originating issue or spec), Correctness (bugs, data loss, scale, missing tests, speed), and Security (exploitable vulnerabilities the change adds, filtered by a second verifier), and report them side by side with severity icons, a `file:L<n>` location on every finding, and a verdict. Can also review a GitHub PR through `gh pr diff` without checking it out. Copied from mattpocock/skills (MIT), with material from ponytail (MIT), caveman (Apache-2.0), and Anthropic's claude-code-security-review (MIT); reads the tracker set up by `setup-hungnguyen-skills`.
- [`commit-changes`](skills/engineering/commit-changes/SKILL.md): group the current changes into ordered, reviewable commits, stage them, and write Conventional Commits messages in English. Owns `PUBLIC-REFERENCES.md`, the convention for naming work and pointing to sources in branch names, commit and merge messages, code comments, and repo docs (self-describing names instead of ticket codes, nothing other contributors cannot open), which `lean-change`, `implement`, `implement-spec`, and `quick-change` follow too. Loads on its own when you or the agent are about to commit.
- [`design-contracts`](skills/engineering/design-contracts/SKILL.md): vocabulary for settling contracts while planning: what a module guarantees and how it fails, which module owns each domain invariant, the classes of bad case, which decisions to settle now versus leave to implementation, and when contracts count as settled (everything more than one part of the plan being shaped relies on, never what a later phase might reuse). Holds definitions only; loaded by `spec-design` and `review-spec`. Builds on `codebase-design`.
- [`domain-modeling`](skills/engineering/domain-modeling/SKILL.md): build and sharpen the project's domain model while you design: challenge terms against `GLOSSARY.md`, probe edge cases, update the glossary as terms resolve, and offer an ADR only for decisions that are hard to reverse, surprising, and a real trade-off. Copied from mattpocock/skills (MIT).
- [`grilling`](skills/engineering/grilling/SKILL.md): interview you in rounds of numbered questions with recommended answers until a plan reaches shared understanding. A round holds several light questions or one heavy one, and each question carries the facts from the session that the choice rests on, so you can answer without reading what the agent read. Adapted from mattpocock/skills (MIT).
- [`handle-code-review-findings`](skills/engineering/handle-code-review-findings/SKILL.md): judge each finding of a `code-review` report (fix, reject, defer, escalate, or already handled), fix every 🔴 and the 🟡 worth fixing, open `follow-up` issues for out-of-scope ones, and stop to ask you only when a fix would change a settled decision, contract, or scope. Owns `JUDGE-FINDINGS.md`, the judging and fixing rules it shares with `handle-pr-comments`. Loads on its own after a review, and runs inside `auto-implement`.
- [`handle-pr-comments`](skills/engineering/handle-pr-comments/SKILL.md): work through the open review comments on your own GitHub PR: judge each one against the PR's scope and spec with the rules in `JUDGE-FINDINGS.md`, show a plan table for your approval, then fix and commit, open `follow-up` issues for deferred items, reply in each comment's language, and resolve the threads. Loads on its own when you ask to handle, address, or resolve review comments on your PR.
- [`implement`](skills/engineering/implement/SKILL.md): implement exactly one ticket test-first at the spec's agreed seams, keep the change lean with `lean-change`, run the checks, and commit; stops on an open blocker, or offers to stack on a blocker's open PR. Does not review: use `code-review` or `auto-implement` for that. Owns `TICKET-IMPLEMENTATION.md`, the build steps it shares with `auto-implement`. User-invoked. Adapted from mattpocock/skills (MIT).
- [`implement-spec`](skills/engineering/implement-spec/SKILL.md): build every ticket of a spec on one integration branch, with a fresh implementer subagent per ticket in its own worktree, started as the task graph's frontier opens, and a merger subagent per finished ticket that closes each ticket once it merges, leaving the spec open; no review or PR. Owns `SPEC-IMPLEMENTATION.md`, the steps it shares with `auto-implement-spec`. User-invoked. Adapted from mattpocock/skills (MIT).
- [`lean-change`](skills/engineering/lean-change/SKILL.md): change code for a task with the least impact on the codebase: reach every place the change touches, prefer the option with the smallest blast radius, reuse before writing new code, and add no speculative abstractions. Loads on its own when an agent implements, fixes, or refactors code. Adapted from [ponytail](https://github.com/DietrichGebert/ponytail) (MIT).
- [`pr`](skills/engineering/pr/SKILL.md): write a PR body that is fast to review, with a summary that picks the right visual for the diff. Copied from mattpocock/skills (MIT).
- [`pr-review-comments`](skills/engineering/pr-review-comments/SKILL.md): post a JSON array of review findings as inline comments on a GitHub PR through `gh`, either as one grouped review or as separate comments; a dry run first skips and reports findings whose line is outside the diff. Copied from giuseppe-trisciuoglio/developer-kit (MIT).
- [`probe`](skills/engineering/probe/SKILL.md): verify a design idea with a throwaway prototype built in its own worktree: a logic demo (a shareable HTML file or a runner inside the repo), UI variants on one route, or a spike that checks one or several third-party APIs or libraries against the current codebase; databases only as a cloned copy, and a Markdown report committed with the prototype to a pushed throwaway branch. Adapted from mattpocock/skills `prototype` (MIT).
- [`quick-change`](skills/engineering/quick-change/SKILL.md): make a small change you ask for in chat, with no ticket or spec: turn the request into one to three done criteria, build it on a new branch with `lean-change` and `tdd` (and `codebase-design` when an interface changes), then run the `auto-implement` review loop against those criteria and open a PR ready for review unless a finding was escalated. Stops on a dirty working tree, and asks before going on when the change's blast radius reaches beyond the criteria. User-invoked.
- [`review-pr`](skills/engineering/review-pr/SKILL.md): review a GitHub PR with `code-review` in a temporary worktree at the PR head, then post the findings as one review of inline comments through `pr-review-comments`; shows you a draft to revise and approve first, or posts right away with `--mode auto` and summarises what it posted. User-invoked.
- [`review-spec`](skills/engineering/review-spec/SKILL.md): check a freshly written spec against the session that planned it (session log, checkpoint, parent issue), glossary, ADRs, and the contracts of what its parts share, in four parallel fresh-context subagents on the most capable model (one per check group, each with a neutral brief), then fix what the spec misses without reopening settled decisions.
- [`roadmap-breakdown`](skills/engineering/roadmap-breakdown/SKILL.md): split a framed request into phases that can each be verified alone and planned into one spec within one session, filtering questions to those that change the phase table, then publish a `plan:roadmap` ticket and its `plan:phase` tickets. Logs the session by the shared `shape/PLANNING-LOG.md`. Loaded only by `shape`.
- [`scout`](skills/engineering/scout/SKILL.md): research a question against primary sources in a background agent and save the cited findings as a Markdown file in the repo. Copied from mattpocock/skills (MIT), renamed from `research`.
- [`setup-hungnguyen-skills`](skills/engineering/setup-hungnguyen-skills/SKILL.md): configure a repo once for the engineering skills: its issue tracker (GitHub, GitLab, local Markdown, or other), the labels the skills apply (including `todo`), and domain doc layout. User-invoked. Adapted from mattpocock/skills `setup-matt-pocock-skills` (MIT).
- [`shape`](skills/engineering/shape/SKILL.md): frame a request wide, then route it to `roadmap-breakdown` or `spec-design`; or resume a plan from its phase or checkpoint issue. Every round tags each open question; a blocker (research with `scout`, prototype with `probe`, or task) becomes a ticket only when you agree, to resolve in its own session. Logs the session through `journal` by `PLANNING-LOG.md`, shared with `spec-design` and `roadmap-breakdown`: each answer recorded, a Mermaid decision map started at the first settled decision, and the log turned off once the convergence round is confirmed, so `to-spec`, `review-spec`, and `to-tickets` write to the published issues instead. A plugin hook (on Pi, `extensions/context-watch.ts`) warns each turn once a planning session's context passes 250K tokens, so you hand off before quality drops. Adapted from the ideas in mattpocock/skills `grill-with-docs` and `wayfinder`. User-invoked.
- [`spec-design`](skills/engineering/spec-design/SKILL.md): settle the solution for a framed request or a phase ticket, asking only settle-now questions as `design-contracts` judges them, logging by the shared `shape/PLANNING-LOG.md`, and converging on what the outcomes share, the testing seams, and the decisions left to implementation; then publishes the spec through `to-spec` as its own issue and runs `review-spec`. Loaded only by `shape`.
- [`tdd`](skills/engineering/tdd/SKILL.md): test-driven development in red-green vertical slices, testing only at agreed seams through public interfaces; owns how seams are chosen (existing, highest, fewest, each with what it catches and misses). Each new test must first fail for the right reason, and every test is checked against `test-writing-principles`. Adapted from mattpocock/skills and Lauren Tan's pstack (both MIT).
- [`test-writing-principles`](skills/engineering/test-writing-principles/SKILL.md): principles for writing tests in any language and framework, each a statement with a good and a bad example: what a good test is, when to use a real dependency or a test double (balancing reliability against cost), setting up a missing test framework or helper package after you approve a proposal, and testing third-party calls with recordings, or with contract-based doubles when recording costs too much. Loads on its own when the agent writes or changes tests; `tdd` loads it too. Adapted from mattpocock/skills (MIT).
- [`to-spec`](skills/engineering/to-spec/SKILL.md): turn the current conversation into a spec and publish it to the issue tracker as its own issue, without interviewing you again; it gathers every settled decision from the whole session, asks only for testing seams the discussion left unagreed, and checks the draft against those decisions before publishing. Works after any session. Adapted from mattpocock/skills (MIT); needs `setup-hungnguyen-skills` run once per repo.
- [`to-tickets`](skills/engineering/to-tickets/SKILL.md): break a spec or plan into tracer-bullet tickets with blocking edges and publish them to the configured tracker. User-invoked. Adapted from mattpocock/skills (MIT); needs `setup-hungnguyen-skills` run once per repo.
- [`vet`](skills/engineering/vet/SKILL.md): research a point from the conversation by checking standards first, then best practice, then how successful projects do it, each claim cited. User-invoked.

- [`wayfinder`](skills/engineering/wayfinder/SKILL.md): plan a huge chunk of work as a shared map of decision tickets on the tracker and resolve them one per session until the way is clear; kept beside `shape` to compare the two. Copied from mattpocock/skills (MIT), with ticket types renamed to `scout` and `probe`. User-invoked.

### Productivity

How sessions talk, log, get named, and find your other repos.

- [`be-short`](skills/productivity/be-short/SKILL.md): answer only the question asked, short and on point, the way you would answer a colleague mid-discussion. User-invoked.
- [`better-talk`](skills/productivity/better-talk/SKILL.md): chat replies that answer first, read like one person talking to another, judge your claims on the facts rather than echoing them, name issues, tickets, and decisions by what they are rather than by a bare code, and ask questions you can answer at once, in any language. Always on: plugin hooks load it at session start and reload it if its rules drop out of context; on Pi, `extensions/better-talk.ts` puts its rules in the system prompt.
- [`dig-in`](skills/productivity/dig-in/SKILL.md): dig into a topic at your goal and level, with a scouted map, a proposed output format and writing style, and a fresh researcher per part. User-invoked.
- [`handoff`](skills/productivity/handoff/SKILL.md): compact the current conversation into a handoff document in the OS temp directory, with suggested skills for the next agent, referencing specs, issues, commits, the session log, and other log files by path instead of copying them; in a planning session it names the planning skill to continue with and links open blocker tickets and the plan's checkpoint. An optional argument says what the next session will focus on. Adapted from mattpocock/skills (MIT). User-invoked.
- [`huh`](skills/productivity/huh/SKILL.md): explain again something you did not understand (a hint you give, or the last message), in short, simple words with the project's own terms. User-invoked.
- [`journal`](skills/productivity/journal/SKILL.md): temporary memory for moving work to a new session. Turn by turn, before replying, it logs into a gitignored `<repo>/.journal-log/` file only what a new agent could not get back by itself: your decisions with their reason (about 3 to 5 sentences) and the options you rejected, what you told the agent, corrections, approaches ruled out, and open questions. It leaves out what the code or a lookup gives back, explanations, progress, and the content of specs or tickets. Entries are titled in plain words instead of codes such as D7, stand alone, and are edited in place rather than by script; a settled question or a replaced decision is removed in the same edit. Pass `off` to stop. Sections added by other skills, such as the `spec-design` decision map, are kept each turn too. While it is on, a plugin hook (on Pi, `extensions/journal.ts`) adds the reminder in `scripts/reminder.txt` each turn, including what to add to a handoff. Needs `python3`. On Codex, trust the plugin hook in `/hooks` first.
- [`loop`](skills/productivity/loop/SKILL.md): repeat a piece of work in rounds until a checkable desired outcome holds, a stop condition fires, or a round limit is reached; refuses to start without a checkable outcome and proposes one instead. Loads on its own when you or another skill ask to loop until an outcome is met.
- [`minimap`](skills/productivity/minimap/SKILL.md): build or update a home repo, one place to start agent sessions from, that maps your other repos as `{{name}}` placeholders with local paths kept out of git, loads each repo's own rules and links its skills, plugins, and MCP servers through a script, and opens each part of the map only when a task reaches it. Inspired by Matt Pocock's [The Home Repo Pattern](https://www.aihero.dev/the-home-repo-pattern). User-invoked; needs `python3`.
- [`name-session`](skills/productivity/name-session/SKILL.md): name the current Claude Code, Codex, or Pi session with local Ollama and an optional hint. User-invoked.
- [`namer-service`](skills/productivity/namer-service/SKILL.md): check and start the shared Ollama service, and download `qwen2.5:3b` when missing. User-invoked.
- [`optimize-my-usage`](skills/productivity/optimize-my-usage/SKILL.md): interview subscription accounts and work/break hours, propose staggered usage-window triggers, then set up isolated Claude Code and Codex profiles and approved jobs on macOS, Linux, or Windows. Includes optional cloud and wake guidance, quota inspection, and status scripts. User-invoked; needs Python 3.10+.
- [`tldr`](skills/productivity/tldr/SKILL.md): summarize an article (URL, pasted text, or local file) in its own structure, keeping the argument chain, the why behind each claim, and one concrete anchor per claim, so you hold the whole idea without reading it again. Free-form instructions after the source steer the output. User-invoked.
- [`to-todo`](skills/productivity/to-todo/SKILL.md): record work you want to do later as one or more tickets labelled `todo`, taken from what you type after the name or from the current conversation; the body is a short context plus the work for a long session, or your own words for a short request, and you see the ticket before it is created. User-invoked; needs `setup-hungnguyen-skills` run once per repo.

### Tooling

Wrappers around specific CLIs and services.

- [`gkg`](skills/tooling/gkg/SKILL.md): search definitions, find references, and map a repo with the GitLab Knowledge Graph CLI and MCP tools.
- [`skills-npx`](skills/tooling/skills-npx/SKILL.md): install or remove one or more third-party skills with `npx skills@latest`, after searching by name if needed and asking for agents and scope (global, project, or stealth project). User-invoked.

## Credits

These skills stand on the shoulders of great minds. The ideas that shape this repo come from their work, and they deserve the credit:

| Skill set | The great mind behind it | What I learned from it |
| --- | --- | --- |
| [pstack](https://github.com/cursor/plugins/tree/main/pstack) | Lauren Tan ([@poteto](https://github.com/poteto)) | A rigorous engineering discipline for agents: understand first, verify the result for real, and ship with care. |
| [caveman](https://github.com/JuliusBrussee/caveman) | Julius Brussee ([@JuliusBrussee](https://github.com/JuliusBrussee)) | The bold insight that fewer tokens often do the trick, and that an agent's words should earn their place. |
| [skills](https://github.com/mattpocock/skills) | Matt Pocock ([@mattpocock](https://github.com/mattpocock)) | Practical skills for real engineers, written with the clarity of a world-class teacher. |
| [ponytail](https://github.com/DietrichGebert/ponytail) | Dietrich Gebert ([@DietrichGebert](https://github.com/DietrichGebert)) | A lazy senior developer's mindset: solve the whole problem with the least new code, the idea behind `lean-change`. |
| [developer-kit](https://github.com/giuseppe-trisciuoglio/developer-kit) | Giuseppe Trisciuoglio ([@giuseppe-trisciuoglio](https://github.com/giuseppe-trisciuoglio)) | Review findings posted as inline PR comments, each checked against the diff before it goes out, the idea behind `pr-review-comments` and `review-pr`. |
| [The Home Repo Pattern](https://www.aihero.dev/the-home-repo-pattern) | Matt Pocock ([@mattpocock](https://github.com/mattpocock)) | One repo to start every session from, with pointers to the rest, the idea behind `minimap`. |

Thank you for sharing your thinking so openly.
