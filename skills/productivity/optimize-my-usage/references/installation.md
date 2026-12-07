# Installation and lifecycle

## Files and ownership

Install under the current user's `~/.optimize-my-usage` (on Windows, the user's home directory). This is client configuration isolation, not a replacement OS home. Require Python 3.10+ and working IANA time-zone data; on Windows, check `zoneinfo.ZoneInfo` and install the `tzdata` package with the user's permission if needed.

```text
~/.optimize-my-usage/
  config.json
  runtime.py
  ok.txt
  bin/
    claude-work             # .ps1 on Windows
    codex-backup
    oms-trigger             # profile name argument
    oms-status
  claude-work/              # CLAUDE_CONFIG_DIR
  codex-backup/             # CODEX_HOME
  logs/
  jobs/                     # rendered definitions and registration inventory
```

Use owner-only permissions on directories and credential/config/log files where POSIX permissions apply. On Windows, preserve private current-user ACLs. Reject symlinked profile homes or destinations that escape the installation root. Never copy the user's normal settings, tokens, or plugins into these homes. Never print credentials or collect them in `config.json`.

## Materialize the bundled runtime

Copy `assets/runtime.py` to the installation root. It contains the child-process isolation, auth/usage reads, lateness check, trigger, and status logic. Adapt only where installed CLI help or verified protocol differs. Read its argument parser and tests before rendering wrappers; they are the executable source of truth for the config schema and interface. CLI actions are `profile NAME [client arguments...]`, `trigger NAME`, and `status`, with `--root` pointing at the installation. Write `ok.txt` containing `Reply only with OK`.

Resolve Python and each client binary to absolute paths. For Claude Code, prefer the actual CLI binary rather than an existing gateway shell alias. On Windows, ensure the executable is directly invocable; handle `.cmd` launchers deliberately rather than constructing unquoted shell commands.

Render `assets/profile.sh.template` or `assets/profile.ps1.template` for each profile, and the matching `oms-trigger`/`oms-status` templates once per installation. Substitute each placeholder as a single properly quoted argument, not by concatenating unchecked labels. A rendered shell wrapper has this shape:

```sh
#!/bin/sh
exec '/absolute/python3' '/absolute/.optimize-my-usage/runtime.py' \
  --root '/absolute/.optimize-my-usage' profile claude-work "$@"
```

The status and trigger wrappers use `status` and `trigger "$@"` respectively. Use a PowerShell equivalent with the call operator and `@args`, propagating `$LASTEXITCODE`; scheduler jobs can call Python directly and avoid PowerShell execution-policy dependencies. Do not change execution policy globally.

Each profile config records `name`, `agent` (`claude` or `codex`), absolute `executable`, verified `model`, `timezone` (IANA), and `schedules` (objects with `time: "HH:MM"` and `days: [1,2,3,4,5]`, ISO weekdays). The top-level object contains `profiles` and `max_lateness_minutes: 60`. Optional `claude_usage_verified: true` enables the experimental Claude read only after it has been verified to avoid a model turn; otherwise quota remains unknown. Runtime logs use `logs/<profile>.jsonl` and locks use `locks/`. Preserve interview information (plan verification, preferences, work/break intervals, AFK demand, observation timestamps) alongside runtime fields so reruns need not repeat the interview. Store no secrets. Maintain a job inventory with exact labels and definition paths for later changes. Write config atomically and inspect any existing file before replacing it.

Explicitly set `cli_auth_credentials_store = "file"` in a new Codex profile's `config.toml`. Do not overwrite an existing profile's config without inspection and approval.

## Login handoff

Show commands with actual absolute paths, not `~` or shell aliases. Example forms:

```sh
'/Users/example/.optimize-my-usage/bin/claude-work' auth login
'/Users/example/.optimize-my-usage/bin/codex-backup' login
```

On Windows use `& 'C:\Users\example\.optimize-my-usage\bin\claude-work.ps1' auth login`. If local execution policy blocks the wrapper, offer the equivalent direct Python command rather than changing the policy. Let the user pick the correct browser account for each login. A browser session can otherwise choose the same identity twice. Check account identity and authentication method after each login; do not use logout in the user's ordinary profile.

## Optional PATH changes

Jobs use absolute paths and need no PATH changes. Give the user a shell-specific snippet only if they want short interactive commands:

- Bash/Zsh: add `export PATH="$HOME/.optimize-my-usage/bin:$PATH"` to their shell startup file once.
- Fish: `fish_add_path "$HOME/.optimize-my-usage/bin"`.
- PowerShell: add the bin directory to the user PATH or `$PROFILE` once; show the exact proposed change first. `.ps1` commands remain subject to execution policy.

## Reruns and removal

For schedule changes, preserve profile homes and credentials, replace only owned job definitions, unregister obsolete owned jobs, and verify the new registration. For account additions, leave existing accounts untouched. For removal, show the affected jobs and credential directory and obtain confirmation before deleting. Offer credential retention when useful.

Uninstall by disabling/unregistering jobs first, then removing only the installation's files after explicit confirmation. Stop on unexpected symlinks or paths. Do not restore a whole historical crontab over newer edits; remove only marked owned lines. Remove only the exact PATH snippet that was added, if requested.

Cloud tasks and system wake settings are separate. Show their recorded names and manual removal instructions. Never clear all `pmset` schedules or power settings automatically; other software may own them.
