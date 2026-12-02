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

Used by `/shape`. A **plan issue** holds one plan; **blocker** and **phase** tickets are its sub-issues.

- **Labels**: `plan`, `plan:roadmap`, `plan:phase`, `plan:scout`, `plan:probe`. Create each on first use (`gh label create <name>`); they are not part of the six standard labels.
- **Plan issue**: `gh issue create --label plan`. Rewrite the whole body at each checkpoint with `gh issue edit <n> --body-file <file>`. Swap labels with `--add-label` / `--remove-label`.
- **Sub-issue**: see **Make an issue a sub-issue of a parent**. Create blockers and phases with `gh issue create --parent <plan> --label <label>`.
- **Blocking**: GitHub's **native issue dependencies**. Add an edge with `gh api --method POST repos/<owner>/<repo>/issues/<blocked>/dependencies/blocked_by -F issue_id=<blocker-db-id>`, where `<blocker-db-id>` is the blocker's numeric **database id** (`gh api repos/<owner>/<repo>/issues/<n> --jq .id`, _not_ the `#number` or `node_id`). Where dependencies aren't available, fall back to a `Blocked by: #<n>, #<n>` line at the top of the blocked body.
- **Open blockers of a plan**: list the plan's open sub-issues labelled `plan:scout` or `plan:probe` (`gh issue list --state open --label plan:scout`, scoped to the plan's sub-issues; repeat for `plan:probe`).
- **Resolve a blocker**: `gh issue comment <n> --body "<result>"`, then `gh issue close <n>`.
