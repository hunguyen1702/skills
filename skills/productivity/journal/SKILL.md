---
name: journal
description: Log the session's findings, decisions, and open questions turn by turn into <repo>/.journal-log/. Pass "off" to stop.
argument-hint: "[off | <log path>]"
---

# Journal

Record the session while its full context is still in front of you. A summary written at the end drops the findings and rationale that whoever reads the log later needs, so log each turn as it happens. The session can be of any kind: planning a feature, debugging, researching options, or learning a concept.

`<journal>` below means the folder containing this file. `<script>` means `python3 <journal>/scripts/journal.py`; run it from the repo root. The script records on/off per session in `.journal-log/status.json`, reading the session id from the agent's environment. While logging is on, a hook (on Pi, an extension) adds a reminder to every user message, so logging survives a long session.

## When the skill is loaded

**With `off`**: check the conversation for decisions, findings, or open questions not yet in the log and add them. Then run `<script> off` and tell the user the log path. Never delete the log, and add no summary or conclusion: the log records information, not verdicts.

**Otherwise**, run `<script> on` first, whether the user invoked the skill or another skill loaded it; without it no reminder fires on later turns. Then find the log to continue, in this order:

1. A log path passed as the argument.
2. A log path already in the conversation, such as one written in a handoff document.
3. `<script> list`: when one listed log clearly matches the session's topic, ask the user whether to continue it or start a new one.

Attach an existing log with `<script> attach --log <path>`, then read it before logging anything.

With no log to continue, judge whether the conversation already holds something to record. When it does, create the log with `<script> new --slug <slug> --title <title>`. The slug is a short English name for the topic; the title is in the conversation's language. When it does not, create nothing yet and wait for the next messages.

## Every turn while logging is on

Update the log before you reply, so the reply ends the turn and no turn ends before its entry is written. Update it only when the turn settled something that changes or constrains the session's work: someone continuing the work without that entry would go wrong or have to ask again. That covers findings, decisions, questions the user has not answered yet, and the user's view on the work's direction, even before anything is decided. A turn that only helped the user follow along records nothing, however useful the answer, such as explaining existing code, confirming the user's understanding, or clarifying your last reply. When the user says to log a turn or not to, do that. Record the substance, not a transcript of the exchange.

Adding an entry needs none of the log's content: edit it in under its section heading. Read a section only when you change an entry already in it, such as superseding a decision or moving an open question, and read the whole log only when you attach to it. When your file-edit capability requires a read before editing, reading the first few lines satisfies it.

Record only what bears on the user's questions, problems, and decisions. Leave out what a model could infer again by reading the code or the repo, such as lists of files and lines or counts a search would return; record the conclusion and its reason instead. Keep each entry to a few sentences; when the detail runs longer, put it in a file or issue and point to it. Each entry stands on its own: write what was settled, not a pointer such as "as in Q6", so a reader of one entry needs no other. A session may have few or no decisions, as when debugging or learning; then the findings carry the log.

## Log template

`<script> new` creates the file from the block below; that block is the only copy of the template. Write the log in the language of the conversation. These are its base sections; another skill may add more (see below):

```markdown
# Session Notes: {title}

## Objective

## Key Findings

## Decisions

## Open Questions

## References
```

- **Objective**: what the session is for: the feature to plan, the bug to fix, the question to answer, the topic to learn. Update it when the scope changes.
- **Key Findings**: verified facts the session established, from research, comparisons, experiments, or hypotheses ruled out. One line each: the question the user asked or the problem that raised it, the finding, and its source.
- **Decisions**: what the user chose, such as a design, a fix, or a tool, each with its rationale. When a later decision replaces one, keep the old entry, mark it superseded by the new one, and give the reason for the change.
- **Open Questions**: only the questions still open now, each with the options on the table and any status tag a planning skill gives it. When one settles, delete it here and record the outcome in Decisions or Key Findings, so each item lives in one place. Progress and next steps belong in a checkpoint or handoff, not here.
- **References**: code paths, documents, URLs, and commit hashes the findings and decisions cite.

Keep comparison tables as tables. Edit the existing file in place with your file-edit capability, not a script, so each change stays visible to the user; never rewrite it from memory, which loses entries.

Another skill may add a section outside the template, such as a decision map. Such a section opens with a comment saying how to keep it. Each turn, update every such section in the log by its comment, as you do the base sections. When the skill that owns a section requires it and the section is missing, add it.
