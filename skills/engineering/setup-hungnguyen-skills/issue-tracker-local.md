# Issue tracker: Local Markdown

Issues and specs for this repo live as markdown files in `.scratch/`.

## Conventions

- One feature per directory: `.scratch/<feature-slug>/`
- The spec is `.scratch/<feature-slug>/spec.md`
- Implementation issues are one file per ticket at `.scratch/<feature-slug>/issues/<NN>-<slug>.md`, numbered from `01`, never a single combined tickets file
- Triage state is recorded as a `Status:` line near the top of each issue file (see `triage-labels.md` for the label strings)
- Comments and conversation history append to the bottom of the file under a `## Comments` heading

## When a skill says "publish to the issue tracker"

Create a new file under `.scratch/<feature-slug>/` (creating the directory if needed).

## When a skill says "fetch the relevant ticket"

Read the file at the referenced path. The user will normally pass the path or the issue number directly.

## Planning operations

Used by the "shape", "checkpoint", "roadmap-breakdown", and "spec-design" skills. A **plan** is a folder; checkpoints, blockers, phases, and specs are files in it.

- **Checkpoint**: `.scratch/<plan>/checkpoints/NN.md`, numbered from `01`, with a `Labels:` line (`checkpoint:shape`, `checkpoint:roadmap-breakdown`, or `checkpoint:spec-design`), a `Status:` line (`open`/`closed`), and, when shaping a phase, a `Part of: <phase file>` line. A new checkpoint starts with `Supersedes: NN`; set the old one to `Status: closed`.
- **Child ticket**: `.scratch/<plan>/issues/NN-<slug>.md`, numbered from `01`, with a `Labels:` line (`blocker:research`, `blocker:prototype`, `blocker:task`, or `plan:phase`), a `Part of:` line naming its checkpoint or roadmap, and a `Status:` line (`open`/`resolved`). The roadmap is `.scratch/<plan>/roadmap.md`; a phase's spec is a file with `Part of: <phase file>`.
- **Blocking**: a `Blocked by: NN, NN` line near the top. A ticket is unblocked when every file it lists is `resolved`.
- **Latest checkpoint**: the highest-numbered checkpoint with `Status: open`, under the phase when there is one.
- **Open blockers of a checkpoint**: scan `.scratch/<plan>/issues/` for files with a `blocker:` label, `Part of:` that checkpoint, and `Status: open`.
- **Resolve a blocker**: append the result under an `## Answer` heading, then set `Status: resolved`.

## Wayfinding operations

Used by the "wayfinder" skill. The **map** is a file with one **child** file per ticket.

- **Map**: `.scratch/<effort>/map.md` (the Notes / Decisions-so-far / Fog body).
- **Child ticket**: `.scratch/<effort>/issues/NN-<slug>.md`, numbered from `01`, with the question in the body. A `Type:` line records the ticket type (`scout`/`probe`/`grilling`/`task`); a `Status:` line records `claimed`/`resolved`.
- **Blocking**: a `Blocked by: NN, NN` line near the top. A ticket is unblocked when every file it lists is `resolved`.
- **Frontier**: scan `.scratch/<effort>/issues/` for files that are open, unblocked, and unclaimed; first by number wins.
- **Claim**: set `Status: claimed` and save before any work.
- **Resolve**: append the answer under an `## Answer` heading, set `Status: resolved`, then append a context pointer (gist + link) to the map's Decisions-so-far in `map.md`.
