# Issue tracker: GitHub

Issues and specs for this repo live as GitHub issues. Use the `gh` CLI for all operations.

## Conventions

- **Create an issue**: `gh issue create --title "..." --body "..."`. Use a heredoc for multi-line bodies.
- **Read an issue**: `gh issue view <number> --comments`, filtering comments by `jq` and also fetching labels.
- **List issues**: `gh issue list --state open --json number,title,body,labels,comments --jq '[.[] | {number, title, body, labels: [.labels[].name], comments: [.comments[].body]}]'` with appropriate `--label` and `--state` filters.
- **Make an issue a sub-issue of a parent**: `gh issue create --parent <parent> ...`, or `gh issue edit <parent> --add-sub-issue <child>` afterwards (`gh` 2.94+). Older `gh`: `gh api --method POST repos/<owner>/<repo>/issues/<parent>/sub_issues -F sub_issue_id=<child-db-id>` (database id, as in **Blocking** below). Without sub-issues, put `Part of #<parent>` at the top of the child body.
- **Comment on an issue**: `gh issue comment <number> --body "..."`
- **Apply / remove labels**: `gh issue edit <number> --add-label "..."` / `--remove-label "..."`
- **Close**: `gh issue close <number> --comment "..."`

Infer the repo from `git remote -v`; `gh` does this automatically when run inside a clone.

## When a skill says "publish to the issue tracker"

Create a GitHub issue.

## When a skill says "fetch the relevant ticket"

Run `gh issue view <number> --comments`.

## Planning operations

Used by the "shape", "checkpoint", "roadmap-breakdown", and "spec-design" skills. A **checkpoint** issue holds the saved state of one plan; a save rewrites its body. **Blocker** tickets are sub-issues of the phase being shaped, or stand alone. A **roadmap** issue holds **phase** tickets as sub-issues.

- **Labels**: `checkpoint:shape`, `checkpoint:roadmap-breakdown`, `checkpoint:spec-design`, `blocker:research`, `blocker:prototype`, `blocker:task`, `plan:roadmap`, `plan:phase`. Create each on first use (`gh label create <name>`); they are not part of the standard labels.
- **Checkpoint**: `gh issue create --label checkpoint:<skill>`, or with `--parent <phase>` when shaping a phase. Save again with `gh issue edit <n> --body-file <file>`, swapping the `checkpoint:` label when the running skill changed.
- **Sub-issue**: see **Make an issue a sub-issue of a parent**. Create blockers with `gh issue create --label blocker:<type>`, adding `--parent <phase>` when shaping a phase; phases with `--parent <roadmap> --label plan:phase`, and a phase's spec with `--parent <phase>`.
- **Blocking**: GitHub's **native issue dependencies**. Add an edge with `gh api --method POST repos/<owner>/<repo>/issues/<blocked>/dependencies/blocked_by -F issue_id=<blocker-db-id>`, where `<blocker-db-id>` is the blocker's numeric **database id** (`gh api repos/<owner>/<repo>/issues/<n> --jq .id`, _not_ the `#number` or `node_id`). Where dependencies aren't available, fall back to a `Blocked by: #<n>, #<n>` line at the top of the blocked body.
- **Checkpoint of a phase**: `gh api repos/<owner>/<repo>/issues/<phase>/sub_issues --jq '.[] | select(.state == "open") | select(any(.labels[]; .name | startswith("checkpoint:"))) | .number'`.
- **Open blockers of a phase**: `gh api repos/<owner>/<repo>/issues/<phase>/sub_issues --jq '.[] | select(.state == "open") | select(any(.labels[]; .name | startswith("blocker:"))) | "#\(.number) \(.title) \([.labels[].name] | join(","))"'`.
- **Resolve a blocker**: `gh issue comment <n> --body "<result>"`, then `gh issue close <n>`.

## Wayfinding operations

Used by the "wayfinder" skill. The **map** is a single issue with **child** issues as tickets.

- **Map**: a single issue labelled `wayfinder:map`, holding the Notes / Decisions-so-far / Fog body. `gh issue create --label wayfinder:map`.
- **Child ticket**: an issue linked to the map as a GitHub sub-issue (see **Make an issue a sub-issue of a parent**). Where sub-issues aren't enabled, add the child to a task list in the map body and put `Part of #<map>` at the top of the child body. Labels: `wayfinder:<type>` (`scout`/`probe`/`grilling`/`task`). Once claimed, the ticket is assigned to the driving dev.
- **Blocking**: GitHub's **native issue dependencies**, the canonical, UI-visible representation. Add an edge with `gh api --method POST repos/<owner>/<repo>/issues/<child>/dependencies/blocked_by -F issue_id=<blocker-db-id>`, where `<blocker-db-id>` is the blocker's numeric **database id** (`gh api repos/<owner>/<repo>/issues/<n> --jq .id`, _not_ the `#number` or `node_id`). GitHub reports `issue_dependencies_summary.blocked_by` (open blockers only, the live gate). Where dependencies aren't available, fall back to a `Blocked by: #<n>, #<n>` line at the top of the child body. A ticket is unblocked when every blocker is closed.
- **Frontier query**: list the map's open children (`gh issue list --state open`, scoped to the map's sub-issues / task list), drop any with an open blocker (`issue_dependencies_summary.blocked_by > 0`, or an open issue in the `Blocked by` line) or an assignee; first in map order wins.
- **Claim**: `gh issue edit <n> --add-assignee @me`, the session's first write.
- **Resolve**: `gh issue comment <n> --body "<answer>"`, then `gh issue close <n>`, then append a context pointer (gist + link) to the map's Decisions-so-far.
