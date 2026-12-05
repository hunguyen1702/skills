---
name: vet
description: Find how large, successful projects solve the problem behind a point from the conversation, and compare that with the current plan, through a fresh-context subagent.
argument-hint: "<what to vet>"
disable-model-invocation: true
---

Vet that point by finding how mature projects already solve the same problem, not by gathering facts about one tool. The "scout" skill answers "what does this API do"; vet answers "how do teams that run this at scale do it, and does our plan hold up against that".

Dispatch a subagent with a fresh context window, so the search is not anchored on the plan it judges. Give it the problem in plain terms, the plan as it stands, and the project's stack and versions. Its job:

1. Find several large, well-maintained projects or vendors that solve this problem in production: open-source codebases, engineering write-ups, or official reference architectures. Prefer projects in the same stack and at a similar scale.
2. For each, record how it solves the problem and why, citing the source (a file in its repo, a design doc, a post by its maintainers).
3. Compare their approaches with the current plan: where the plan matches common practice, where it differs, and what failure the others guard against that the plan does not.
4. Write the findings to one Markdown file, where the repo keeps such notes, and return only the comparison, its confidence, and the file path.

Without subagents, do the search yourself and keep only the comparison in the conversation.

Done when the user has the comparison, each claim backed by a cited source.
