# Issue tracker: Local Markdown

Issues and specs for this repo live as markdown files in `.the-broken-skills/issues/`.

## Conventions

- One feature per directory: `.the-broken-skills/issues/<feature-slug>/`
- The spec is `.the-broken-skills/issues/<feature-slug>/spec.md`
- Implementation issues are one file per ticket at `.the-broken-skills/issues/<feature-slug>/issues/<NN>-<slug>.md`, numbered from `01`, never a single combined tickets file
- Triage state is recorded as a `Status:` line near the top of each issue file (see `triage-labels.md` for the label strings)
- Comments and conversation history append to the bottom of the file under a `## Comments` heading

## When a skill says "publish to the issue tracker"

Create a new file under `.the-broken-skills/issues/<feature-slug>/` (creating the directory if needed).

## When a skill says "fetch the relevant ticket"

Read the file at the referenced path. The user will normally pass the path or the issue number directly.

## Planning operations

Used by the "shape", "checkpoint", "roadmap-breakdown", and "spec-design" skills. A **plan** is a folder; checkpoints, blockers, phases, and specs are files in it.

- **Checkpoint**: `.the-broken-skills/issues/<plan>/checkpoint.md`, or `.the-broken-skills/issues/<plan>/checkpoint-<phase>.md` when shaping a phase, with a `Labels:` line (`checkpoint:shape`, `checkpoint:roadmap-breakdown`, or `checkpoint:spec-design`), a `Status:` line (`open`/`closed`), and, when shaping a phase, a `Part of: <phase file>` line. A save rewrites the file.
- **Child ticket**: `.the-broken-skills/issues/<plan>/issues/NN-<slug>.md`, numbered from `01`, with a `Labels:` line (`blocker:research`, `blocker:prototype`, `blocker:task`, or `plan:phase`), a `Part of:` line naming its phase or roadmap (a blocker outside a phase has none), and a `Status:` line (`open`/`resolved`). The roadmap is `.the-broken-skills/issues/<plan>/roadmap.md`; a phase's spec is a file with `Part of: <phase file>`.
- **Blocking**: a `Blocked by: NN, NN` line near the top. A ticket is unblocked when every file it lists is `resolved`.
- **Checkpoint of a phase**: the checkpoint file with `Part of:` that phase and `Status: open`.
- **Open blockers of a phase**: scan `.the-broken-skills/issues/<plan>/issues/` for files with a `blocker:` label, `Part of:` that phase, and `Status: open`.
- **Resolve a blocker**: append the result under an `## Answer` heading, then set `Status: resolved`.

## Wayfinding operations

Used by the "wayfinder" skill. The **map** is a file with one **child** file per ticket.

- **Map**: `.the-broken-skills/issues/<effort>/map.md` (the Notes / Decisions-so-far / Fog body).
- **Child ticket**: `.the-broken-skills/issues/<effort>/issues/NN-<slug>.md`, numbered from `01`, with the question in the body. A `Type:` line records the ticket type (`scout`/`probe`/`grilling`/`task`); a `Status:` line records `claimed`/`resolved`.
- **Blocking**: a `Blocked by: NN, NN` line near the top. A ticket is unblocked when every file it lists is `resolved`.
- **Frontier**: scan `.the-broken-skills/issues/<effort>/issues/` for files that are open, unblocked, and unclaimed; first by number wins.
- **Claim**: set `Status: claimed` and save before any work.
- **Resolve**: append the answer under an `## Answer` heading, set `Status: resolved`, then append a context pointer (gist + link) to the map's Decisions-so-far in `map.md`.
