---
name: consolidate-knowledge
description: "Audit a repo's agent instructions and docs for conflicts, duplicates, outdated points, and text the source code already makes plain, then file every finding as one prioritised GitHub issue labelled improvement."
disable-model-invocation: true
---

# Consolidate Knowledge

Find the knowledge in a repo's agent instructions and docs that bloats an agent's context without guiding it, and record it as one GitHub issue the user works through later. This skill only reports; it never edits the files it audits.

## Axes

The audit covers two axes. A file belongs to one axis only; when it fits both, it belongs to the agent instruction axis.

- **Agent instruction**: `AGENTS.md`, `CLAUDE.md`, and their `.local.md` variants at any depth, files under `.cursor/rules/` and `docs/agents/`, and every file these reference by link or import, followed transitively.
- **Doc**: README files, files under `docs/`, and every other Markdown file in the repo. Leave out changelogs, licenses, generated or vendored files, gitignored files, and files that are the repo's product rather than docs about it (such as skill bodies in a skills repo or posts in a blog repo).

## Finding types

- **Conflict**: two or more statements give incompatible instructions or incompatible facts about the same subject. A statement in a doc that contradicts an agent instruction counts.
- **Outdated**: a statement no longer matches the repo (it names files, commands, APIs, versions, or flows that changed or no longer exist), or it is history that no longer guides any current work.
- **Duplicate**: the same rule or fact is stated in more than one place, whatever the wording.
- **Redundant**: an agent can infer the whole statement by reading the source code or config, such as a directory listing, a copy of the scripts in `package.json`, or a description of what a function's code plainly does. Reasons, unwritten conventions, and gotchas the code does not reveal are never redundant.

## Steps

### 1. Check GitHub access

The output is a GitHub issue, so confirm before any search that `gh` is installed and authenticated and that the repo has a GitHub remote. When any of these fails, stop and tell the user which one; do not write the findings anywhere else.

### 2. Map the axes

List every file in each axis, so the searches in step 3 cover the same ground. Done when both lists are complete, every reference from an agent instruction file has been followed to its end, and no file is on both lists.

### 3. Search each axis twice

Start two subagents per axis, four in total, each with a fresh context window, all in parallel. Two independent searches of the same axis catch what one misses and confirm each other's findings.

Give each subagent the same brief for its axis:

- The file list of its axis, and the other axis's list so it can find conflicts and duplicates that cross axes.
- The **Finding types** section, pasted in full.
- The rule that it may read source code and git history to prove an outdated or redundant finding.
- The finding format: type, every source as `path:line` with a short quote, the problem in one or two sentences, a proposal (what to keep where, what to delete, what to fix), and for a redundant finding the code path that makes the statement inferable.
- The demand to report every finding, not a sample.

Keep the briefs neutral: leave out any finding you suspect, so each subagent searches without a lead.

When you cannot start subagents, search each axis yourself, one axis at a time, and treat every finding as found by one searcher.

### 4. Merge and verify

Merge the two reports of each axis by union, then merge findings across axes. Two findings are the same when they name the same problem in the same sources.

- A finding both searchers of an axis reported is confirmed as `both agents`.
- A finding only one searcher reported: open its sources and check it against the **Finding types** definitions. Keep it as `one agent, verified by orchestrator` when it holds; drop it when it does not.
- A redundant finding without a code path that makes the statement inferable is dropped.
- A finding whose sources span both axes gets the aspect `cross`; the others take their axis, `agent-instruction` or `doc`.

Done when every finding is either kept with a confidence value or dropped.

### 5. Rank

Order the findings so the user fixes the most harmful first: conflict, then outdated, then duplicate, then redundant. Conflicting or wrong instructions mislead an agent; duplicate and redundant text only costs tokens. Within one type, put findings that touch an agent instruction file (`agent-instruction` and `cross`) before `doc`, because agent instructions load into every session. Number the findings from 1 in this order.

### 6. Publish

When no finding survived step 4, tell the user and create no issue.

Otherwise create the `improvement` label when the repo does not have it, then create one issue with that label, the title `Knowledge consolidation <YYYY-MM-DD>`, and the body below in English. Report the issue URL and the index table to the user.

```markdown
| # | Aspect | Type | Title |
|---|---|---|---|
| 1 | agent-instruction | conflict | <short title> |

### 1. [<aspect>] <short title>
- Type: conflict | outdated | duplicate | redundant
- Sources:
  - `path:line`: "<short quote>"
- Problem: <one or two sentences>
- Proposal: <what to keep where, what to delete, what to fix>
- Confidence: both agents | one agent, verified by orchestrator
```

For a redundant finding, list the code path that makes the statement inferable as the last source.
