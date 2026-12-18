---
name: setup-the-broken-skills
description: "Configure this repo for the engineering skills: its issue tracker, the label vocabulary the skills apply, and the domain doc rules, kept in a hidden .the-broken-skills/ folder, in normal or stealth mode. Run once before first use of the other engineering skills."
disable-model-invocation: true
---

# Setup The Broken Skills

Write the per-repo config the engineering skills read into `.the-broken-skills/` at the repo root:

- `issue-tracker.md`: where issues live and how to reach them.
- `triage-labels.md`: the tracker strings for the canonical labels the skills apply.
- `domain.md`: how skills read `GLOSSARY.md` and ADRs. It covers single- and multi-context repos alike, so it needs no choice.
- `issues/`: issue files, only when the tracker is local.

Setup never edits `CLAUDE.md`, `AGENTS.md`, or any other committed file outside that folder. A session hook (on Pi, an extension) reads the folder at each session start and tells the agent where each doc is.

`<setup>` below means `python3 <skill>/scripts/setup.py`, where `<skill>` is the folder containing this file. The script does the fixed part; you do only what needs judgment.

## 1. Ask

Ask the user three questions in one message, each with what follows from each option:

1. **Mode.** Offer both with no recommendation; the choice is the user's.
   - **normal**: the folder is committed, so teammates who clone the repo get the same config. The journal log inside it is never tracked.
   - **stealth**: the folder goes into the repo's git exclude file, so git sees none of it and the config stays on this machine.
2. **Issue tracker.** Propose the one the git remote points at: **github** (uses `gh`) or **gitlab** (uses `glab`). The other options are **local** (issues as Markdown files under `.the-broken-skills/issues/`, for solo repos or repos without a remote) and **other** (Jira, Linear, and so on; ask the user to describe the workflow in one paragraph).
3. **Labels.** Keep the default triage labels, each tracker string equal to its name? Recommend yes. On no, collect the user's existing label names so the skills apply them instead of creating duplicates.

Done when the user has answered all three.

## 2. Run the script

Run `<setup> init --mode <mode> --tracker <tracker>` from inside the repo. It creates the folder, copies the templates, and sets or removes the exclude entry for the mode. When it reports a doc it kept because the doc already exists, show the user what differs and rerun with `--force` only if they agree; `--force` overwrites every doc.

Done when the script's report lists every doc as written or kept on purpose.

## 3. Fill what needs judgment

- **other** tracker: replace the skeleton in `issue-tracker.md` with the user's workflow, keeping its headings, and name the tracker in the `#` heading. The heading is the summary each session sees.
- Custom labels: edit only the right-hand column of the table in `triage-labels.md`.

Done when no `<...>` placeholder is left in `issue-tracker.md` and the label table matches the user's answers.

## 4. Report

Tell the user which files were written and which mode is set, and that the config reaches the agent from the next session start or clear, not in this session. They can edit the docs directly later; rerun this skill to switch mode or tracker.
