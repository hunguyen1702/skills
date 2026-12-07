# Schedules, sleep, and cloud alternatives

Use absolute Python/runtime/root paths and the current user's account. Render job definitions into the installation's `jobs/` directory and record identifiers before registration. Inspect existing jobs first; never replace an unrelated job. Native scheduler registration must be verified separately from a successful config write. The runtime's 60-minute lateness guard does not wake the machine.

## macOS

Create one owned LaunchAgent per profile under `~/Library/LaunchAgents/`, with a unique label such as `local.optimize-my-usage.claude-work`. Use `ProgramArguments` as an array: absolute Python, runtime path, `--root`, installation root, `trigger`, profile name. Set `WorkingDirectory` to the installation root and output/error paths under its logs. Do not use `RunAtLoad`, which would trigger an unplanned warm-up at login.

Render `StartCalendarInterval` as a dictionary or array of dictionaries containing `Hour`, `Minute`, and `Weekday`. launchd uses Sunday 0 or 7, Monday 1 through Saturday 6. The runtime config uses ISO weekdays Monday 1 through Sunday 7. XML-escape paths through a plist library rather than interpolation.

Register and inspect:

```sh
launchctl bootstrap "gui/$(id -u)" '/absolute/job.plist'
launchctl print "gui/$(id -u)/local.optimize-my-usage.claude-work"
```

Disable with `launchctl bootout "gui/$(id -u)" '/absolute/job.plist'`. A calendar LaunchAgent runs missed events once on wake. The user must already be logged in; a locked screen is not logout. Access to the login Keychain from the actual job still needs an end-to-end check. The earlier claim that cron necessarily cannot read Claude's Keychain was not verified and must not be presented as fact.

### Optional wake instruction

Show `pmset -g sched` first. A repeating wake changes the machine's existing repeating power schedule; obtain the user's agreement before telling them to replace it. Example only:

```sh
sudo pmset repeat wakeorpoweron MTWRFSU 06:28:00
```

Choose a time shortly before the earliest local trigger. Only one repeating wake/power-on pair exists. Later triggers still need the machine awake. The user runs this command; the skill does not. Sleep wake and cold boot are different: FileVault can stop boot before login, so a user LaunchAgent cannot run. Lid state, power, hardware, and unattended sleep can prevent the expected result. Do not promise that a scheduled wake keeps a laptop awake all day.

## Linux

Prefer systemd user timers under `~/.config/systemd/user/`. A service uses `Type=oneshot` and `ExecStart` with absolute paths to runtime `trigger NAME`. A timer uses approved `OnCalendar` entries, `Persistent=true`, and `WantedBy=timers.target`. Use `AccuracySec=1s` and no randomized delay when the user wants close timing. Validate calendar expressions with `systemd-analyze calendar`. Quote systemd arguments with its syntax, not shell syntax.

```sh
systemctl --user daemon-reload
systemctl --user enable --now 'optimize-my-usage-claude-work.timer'
systemctl --user list-timers 'optimize-my-usage-*'
```

Disable with `systemctl --user disable --now '<owned-name>.timer'`. `Persistent=true` catches up missed calendar events; it does not turn on a powered-off machine. User services normally depend on a user manager being active; logout can stop it unless lingering is enabled. Do not enable lingering automatically.

Check `WakeSystem=true` on the actual user timer before recommending privileged setup. Wake alarms require `CAP_WAKE_ALARM`; qualifying sessions on systemd/pam_systemd 254+ may already have it. Older installations and local policies may block it. If unavailable, offer administrator-reviewed system timer setup rather than claiming every Linux user needs sudo. A separate one-shot `sudo rtcwake -m no -t <unix-seconds>` can program hardware wake without suspending immediately; it is not a recurring scheduler. The user must verify hardware support and run privileged commands themselves.

If systemd is unavailable, merge only marked owned lines into the user's crontab after backing it up and inspecting it. For example, mark each line `# optimize-my-usage:<profile>`. Quote absolute paths and escape cron's special `%` character. cron does not catch up after sleep. Keep the runtime time zone and scheduler's time zone aligned; if the implementation cannot set a per-job zone, document the host zone requirement.

## Windows

Use Task Scheduler under the current user, without `RunLevel Highest`. A task with an interactive logon type runs in the existing logged-in session, including when the screen is locked; it does not create a user login after boot. Use one task per profile with the installation prefix in its name. Prefer launching Python directly to avoid PowerShell execution-policy changes.

Build actions with `New-ScheduledTaskAction`, calendar triggers with `New-ScheduledTaskTrigger`, and settings with `New-ScheduledTaskSettingsSet -StartWhenAvailable -WakeToRun`. Daily triggers suit all days; weekly triggers use the selected weekdays. Pass separate quoted arguments for runtime path, root, `trigger`, and profile name. Use a current-user interactive principal and register only after approval. Verify with `Get-ScheduledTask` and `Get-ScheduledTaskInfo`; disable/unregister only the recorded task names.

`WakeToRun` requests a wake; it does not guarantee one. Power policy, battery restrictions, Modern Standby, and hardware can prevent wake. `StartWhenAvailable` can run a missed task later, subject to Task Scheduler behaviour and the runtime lateness guard. Microsoft documents a default ten-minute queue delay; do not promise immediate catch-up. A current-user task may still require policy permission to register; report access-denied errors instead of escalating silently.

If wake timers need enabling, show these commands for the user to review and run, rather than execute them. Elevation depends on power-setting permissions and policy; it is not universally required:

```powershell
powercfg /SETACVALUEINDEX SCHEME_CURRENT SUB_SLEEP RTCWAKE 1
powercfg /SETDCVALUEINDEX SCHEME_CURRENT SUB_SLEEP RTCWAKE 1
powercfg /SETACTIVE SCHEME_CURRENT
```

The battery setting is optional and affects power consumption. Avoid changing it without an explicit choice. Wake timers do not reliably power on a fully shut-down machine. Windows templates were not tested on a Windows host during authoring.

## Claude cloud scheduled tasks

Use this only as an alternative to the same profile's local trigger. Have the user create each task while signed into the intended claude.ai account, at [Claude Code scheduled tasks](https://claude.ai/code/routines), or through the profile's interactive `schedule` command if available. Supply name, approved days/time/time zone, a small supported model, and `Reply only with OK`. Remove unneeded connectors and repository access where supported.

Cloud tasks consume the owning account's subscription usage and work while the laptop sleeps. They do not guarantee exact start times: current docs warn that on-the-hour runs can start several minutes late. Prefer a few minutes past the hour when practical. Preset times are local; a bare five-field cron expression uses UTC unless prefixed with `CRON_TZ=<IANA-zone>`. Check the UI's displayed next run.

The user may need to choose a repository/environment. Do not attach private repository access or create cloud tasks automatically without approval. Local system-prompt override and usage-precheck scripts do not transfer to this hosted task. Mark cloud state as user-confirmed or pending, not locally verified. Ordinary ChatGPT Tasks have not been established as a way to start a Codex quota window; do not recommend them as a verified substitute.

## Sources

- Local `man launchd.plist`, `man launchctl`, `man pmset`, `man crontab` (macOS authoring host).
- [systemd.timer](https://www.freedesktop.org/software/systemd/man/latest/systemd.timer.html)
- [rtcwake manual](https://man7.org/linux/man-pages/man8/rtcwake.8.html)
- [New-ScheduledTaskSettingsSet](https://learn.microsoft.com/en-us/powershell/module/scheduledtasks/new-scheduledtasksettingsset)
- [Register-ScheduledTask](https://learn.microsoft.com/en-us/powershell/module/scheduledtasks/register-scheduledtask)
- [Task Scheduler security contexts](https://learn.microsoft.com/en-us/windows/win32/taskschd/security-contexts-for-running-tasks)
- [Claude scheduled tasks](https://code.claude.com/docs/en/routines)
