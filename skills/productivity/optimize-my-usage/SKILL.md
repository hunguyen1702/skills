---
name: optimize-my-usage
description: Interview you about subscription accounts, work hours, breaks, and AFK work, then propose staggered usage-window triggers. Set up isolated Claude Code and Codex profiles and approved local schedules on macOS, Linux, or Windows, with optional cloud scheduling guidance.
disable-model-invocation: true
---

# Optimize My Usage

Treat the directory containing this file as the skill directory. Resolve bundled paths from there, not the project directory. This skill runs on Claude Code, Codex, and Pi; the bundled account integrations target Claude Code and Codex. For another account client, research its authentication and CLI before adapting anything. Without web or subagent capabilities, use local help and ask the user for missing documentation.

## 1. Establish the installation and accounts

Inspect `~/.optimize-my-usage/config.json` and existing jobs before proposing changes, so reruns preserve credentials and unrelated schedules. If installed, ask whether to change the schedule, add an account, remove an account, or uninstall. Read [installation](references/installation.md) for the layout and removal boundaries. Done when the operation and affected profiles are explicit.

For setup, ask for account client, subscription plan, a short label, and preference order. Use `<client>-<label>` for profile names; suggest `a`, `b` if the user has no label. Never request passwords or tokens in chat. Verify whether each plan currently has a time-window limit; plan names and limits change. Exclude accounts without that limit from warm-up jobs. Done when every account has a unique valid name and a verified limit, or is explicitly marked unknown.

## 2. Prepare isolated profiles and obtain logins

Read [installation](references/installation.md) and [client contracts](references/clients.md). Inspect installed CLI help before using the templates; bundled flags and experimental usage schemas are not guarantees. Resolve absolute executable paths and choose the smallest subscription-supported model available on this account. Do not silently substitute an API-billed model.

Show the directories and files to create, then obtain approval. Materialize the bundled templates under `~/.optimize-my-usage`; keep existing credentials and the user's normal Claude/Codex configuration unchanged. Keep each wrapper in `bin/` and each profile in its own directory. Generate shell wrappers for macOS/Linux and PowerShell wrappers for Windows. See the installation reference for the runtime interface. Done when each wrapper points at its own home, clears gateway overrides, and passes a mocked invocation without a model request.

Print quoted, absolute-path login commands for the user to copy and run interactively. Do not log in on their behalf. Verify Claude uses `claude.ai` authentication; verify Codex uses a ChatGPT subscription and its profile has file-based credentials. Verify identity without printing credentials. If managed settings override isolation, stop that profile and explain the conflict. Done when every included account has a confirmed independent login, or is marked blocked.

## 3. Read current windows and interview the workday

Ask for workdays, work start/end, breaks, expected AFK work during breaks or overnight, and preference between local jobs and optional Claude cloud tasks. Confirm the system time zone, especially when the user travels. Do not infer unlimited weekly quota from a fresh session window.

Attempt a read-only quota lookup for each profile using the client reference. Distinguish unknown usage, an expired window, and an active window. Explain an unsupported lookup rather than inventing reset times; ask the user for dashboard values when needed. Do not send a model ping merely to discover usage without permission, because it may start a window. Done when working intervals and AFK demand are recorded, and each account has a timestamped observation or an explicit unknown status.

## 4. Propose a schedule from criteria

Use the observed windows and user preferences to reason about the schedule; do not apply fixed offsets or divide the day mechanically. Aim for more usable accounts during active work and fewer during breaks, with enough capacity for AFK tasks. Stagger reset opportunities and favour preferred clients. An early trigger is useful only after the preceding window expires. Existing windows cannot be moved or reset by a ping.

Default to one daily trigger per account. Propose extra triggers only when a reset during a break would otherwise delay capacity needed for AFK work, and explain each extra trigger. Account for overnight use and weekly limits. A trigger does not create additional quota, and capacity cannot be guaranteed from reset times alone.

Show a table of profile, workdays, trigger time and time zone, expected reset, reason, and local/cloud execution. Label projected resets as conditional on a successful trigger after expiry. Ask the user to edit or approve the table. Done only when they approve the complete schedule.

## 5. Register approved jobs and explain waking

Read [schedulers](references/schedulers.md) for the host OS. Register only this installation's jobs: LaunchAgents on macOS, systemd user timers on Linux with crontab fallback, or Task Scheduler on Windows. Use absolute paths, current-user execution, and no elevated privileges. The trigger skips execution more than 60 minutes late, checks usage before a ping, and skips a known active window. Unknown quota falls back to a minimal ping after subscription authentication has been verified. Fail closed on invalid or non-subscription authentication.

For Claude cloud scheduling, provide per-account setup values and have the user create the task in the correct account; cloud tasks are an alternative, not an additional duplicate local trigger. They cannot use the local prompt-replacement flags. State that cloud infrastructure may start late too.

Provide OS-specific wake instructions for the user to run themselves. Never execute `sudo`, change power settings, or overwrite an existing wake schedule. Explain sleep, shutdown, locked-session, and hardware limitations from the scheduler reference. Done when every approved schedule has either a verified local registration or a clearly pending cloud setup, and wake instructions are separated from registered jobs.

## 6. Show the installed result

Run `bin/oms-status` without starting a model turn. Show registered job names, profile directories, trigger times, latest outcomes, and quota/reset observations or unknown values. Give full-path commands to inspect, disable, and remove these jobs, plus optional PATH instructions for the user's shell. Confirm that normal CLI settings remain unchanged. Report untested OS branches and experimental usage lookups as such. Done when installed and pending items are distinguishable and no real ping has been sent without approval.
