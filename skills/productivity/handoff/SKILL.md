---
name: handoff
description: Compact the current conversation into a handoff document for another agent to pick up.
argument-hint: "What will the next session be used for?"
disable-model-invocation: true
---

Write a handoff document summarising the current conversation so a fresh agent can continue the work. Save to the temporary directory of the user's OS - not the current workspace.

Include a "suggested skills" section in the document, naming which skills the next agent should call the Skill tool for.

Do not duplicate content already captured in other artifacts (specs, plans, ADRs, issues, commits, diffs). Reference them by path or URL instead.

Redact any sensitive information, such as API keys, passwords, or personally identifiable information.

If the user passed arguments, treat them as a description of what the next session will focus on and tailor the doc accordingly.

When the session is planning with the "shape", "roadmap-breakdown", or "spec-design" skill, name the one running now as the skill the next session loads to continue the plan, and link every open blocker ticket and the plan's checkpoint, if it has one.

Reference the session log by path when the session keeps one, and every other log file the conversation produced or used, such as debug logs or test output saved to a file. Write into the handoff document only what those logs do not already hold, so the next agent reads each fact from one source instead of two copies that can drift apart.
