---
name: to-todo
description: Create one or more tickets labelled `todo` in the project issue tracker, recording work you want to do later. Describe the work after the name; with no description, it takes the work from the current conversation. Shows you the tickets before creating them.
argument-hint: "[work to do later]"
disable-model-invocation: true
---

Create one or more tickets in the issue tracker that record work I want to do later. Take the work from what I typed after the skill name; if I typed nothing, take it from our current conversation. Fit the body to the source: when the work comes out of a long session, write a short context and the work to do, so that I can pick it up cold weeks later; when it comes from a short message, write one short paragraph or keep my words as they are. Apply the tracker label mapped to `todo` in the triage labels file, and create that label first if the tracker does not have it yet. Show me the title, body, and label of each ticket, and create them only after I approve. The issue tracker and triage labels should have been provided to you; if not, tell me to run the "setup-hungnguyen-skills" skill.
