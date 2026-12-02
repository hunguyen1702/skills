# Issue tracker: GitLab

Issues and specs for this repo live as GitLab issues. Use the [`glab`](https://gitlab.com/gitlab-org/cli) CLI for all operations.

## Conventions

- **Create an issue**: `glab issue create --title "..." --description "..."`. Use a heredoc for multi-line descriptions. Pass `--description -` to open an editor.
- **Read an issue**: `glab issue view <number> --comments`. Use `-F json` for machine-readable output.
- **List issues**: `glab issue list -F json` with appropriate `--label` filters.
- **Comment on an issue**: `glab issue note <number> --message "..."`. GitLab calls comments "notes".
- **Apply / remove labels**: `glab issue update <number> --label "..."` / `--unlabel "..."`. Multiple labels can be comma-separated or by repeating the flag.
- **Close**: `glab issue close <number>`. `glab issue close` does not accept a closing comment, so post the explanation first with `glab issue note <number> --message "..."`, then close.
- **Merge requests**: GitLab calls PRs "merge requests". Use `glab mr create`, `glab mr view`, `glab mr note`, etc., the same shape as `gh pr ...` with `mr` in place of `pr` and `note`/`--message` in place of `comment`/`--body`.

Infer the repo from `git remote -v`; `glab` does this automatically when run inside a clone.

## When a skill says "publish to the issue tracker"

Create a GitLab issue.

## When a skill says "fetch the relevant ticket"

Run `glab issue view <number> --comments`.

## Planning operations

Used by `/shape`. A **plan issue** holds one plan; **blocker** and **phase** tickets are its children.

- **Labels**: `plan`, `plan:roadmap`, `plan:phase`, `plan:scout`, `plan:probe`. Create each on first use (`glab label create --name <name>`); they are not part of the six standard labels.
- **Plan issue**: `glab issue create --label plan`. Rewrite the whole body at each checkpoint with `glab issue update <n> --description "$(cat <file>)"`. Swap labels with `--label` / `--unlabel`.
- **Child ticket**: an issue carrying `Part of #<plan>` at the top of its description, with the label for its kind.
- **Blocking**: GitLab's **native blocking link**, posted as a note (`glab issue note <blocked> --message "/blocked_by #<blocker>"`). It needs Premium/Ultimate; otherwise fall back to a `Blocked by: #<n>, #<n>` line at the top of the description.
- **Open blockers of a plan**: `glab issue list -F json` for the labels `plan:scout` and `plan:probe`, keeping the issues whose description starts with `Part of #<plan>` and that are open.
- **Resolve a blocker**: `glab issue note <n> --message "<result>"`, then `glab issue close <n>`.
