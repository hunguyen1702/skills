---
name: journal
description: Keep a log in <repo>/.the-broken-skills/journal-log/ that a new session can pick the work up from, holding what it could not get back by itself - the user's decisions, what the user told you, and open questions - written turn by turn. Pass "off" to stop.
argument-hint: "[off | <log path>]"
---

# Journal

The log is temporary memory for moving the work to a new session when the current one has grown too long or lost quality. A new agent starts with the log, the repo, and whatever it can look up, so the log holds only what it cannot get back on its own. Write it turn by turn, while the context behind each entry is still in front of you; a summary written at the end drops the reasons.

`<journal>` below means the folder containing this file. `<script>` means `python3 <journal>/scripts/journal.py`; run it from the repo root. The script records on/off per session in `.the-broken-skills/journal-log/status.json`, a folder git always ignores, reading the session id from the agent's environment. While logging is on, a hook (on Pi, an extension) adds the reminder in `<journal>/scripts/reminder.txt` to every user message, so logging survives a long session.

## When the skill is loaded

**With `off`**: check the conversation for anything the rules below say to record that is not yet in the log, and add it. Then run `<script> off` and tell the user the log path. Never delete the log, and add no summary or conclusion: the log records information, not verdicts.

**Otherwise**, run `<script> on` first, whether the user invoked the skill or another skill loaded it; without it no reminder fires on later turns. Then find the log to continue, in this order:

1. A log path passed as the argument.
2. A log path already in the conversation, such as one written in a handoff document.
3. `<script> list`: when one listed log clearly matches the session's topic, ask the user whether to continue it or start a new one.

Attach an existing log with `<script> attach --log <path>`, then read it before logging anything.

With no log to continue, judge whether the conversation already holds something to record. When it does, create the log with `<script> new --slug <slug> --title <title>`. The slug is a short English name for the topic; the title is in the conversation's language. When it does not, create nothing yet and wait for the next messages.

## Every turn while logging is on

Update the log before you reply, so the reply ends the turn and no turn ends before its entry is written. Record only what a new agent could not get back by itself:

- The user's decisions with their reasons, and the options the user rejected, so they are not proposed again.
- What the user told you: knowledge, hints, constraints, their view on the work's direction, and what you found by following their lead.
- Corrections: where you looked again and found something different from what the log says.
- Approaches tried and ruled out, with the reason, so they are not tried again.
- Questions still open.

Leave out the rest: what a new agent can find again in the code, the repo, an issue, or a lookup; your explanations to the user, and the user's requests to explain; progress and next steps, which a handoff or checkpoint carries; and the content of what the work produced, such as a spec, tickets, or a PR, whose link goes in References. Put research that took real effort in its own file and point to it. When the user says to log a turn or not to, do that.

Adding an entry needs none of the log's content: edit it in under its section heading. When an entry settles or replaces others, change them in the same update: delete a settled question from Open Questions, and delete a replaced decision, saying in the new entry what it replaces and why, so a new session does not return to it. Read a section only when you change an entry in it, and the whole log only when you attach to it. When your file-edit capability requires a read before editing, reading the first few lines satisfies it.

## Writing entries

Write each entry as `- **<title>**: <content>`, where the title names the item in a few plain words. Refer to an entry by its title, in the log and when you mention it to the user, and number nothing: a code such as D7 means nothing to the user once a session runs long.

Write full sentences with the conclusion first, a few sentences per entry; put longer detail in a file and point to it. A decision entry carries its reason: aim for 3 sentences and go up to 5, and past that only when the decision cannot be stated shorter. Each entry stands on its own, so a reader of one entry needs no other. Mark what the user said that you have not checked.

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

- **Objective**: what the session is for now: the feature to plan, the bug to fix, the question to answer. Rewrite it when the scope changes; a scope change the user decided goes in Decisions.
- **Key Findings**: facts a new agent could not get back by itself: from the user, from following the user's lead, corrections, and approaches ruled out. Each names its source: the user, or where you checked.
- **Decisions**: what the user chose, such as a design, a fix, or a tool, each with its reason and the options the user rejected.
- **Open Questions**: only the questions still open now, each with the options on the table and any status tag another skill gives it.
- **References**: links to the documents, issues, PRs, commits, and files the entries rest on, including what the work produced.

Keep comparison tables as tables. Edit the existing file in place with your file-edit capability, not a script, so each change stays visible to the user; never rewrite it from memory, which loses entries.

Another skill may add a section outside the template, such as a decision map. Such a section opens with a comment saying how to keep it. Each turn, update every such section in the log by its comment, as you do the base sections. When the skill that owns a section requires it and the section is missing, add it.
