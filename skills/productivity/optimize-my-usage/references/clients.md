# Client contracts and evidence

Verify flags against the installed version before materializing templates. No model request or real subscription login was tested while authoring this skill. Sources below were inspected on 2026-12-07; plans, model names, and CLI schemas can change.

## Claude Code profiles

Set `CLAUDE_CONFIG_DIR` to the profile directory. Current authentication docs say settings, history, `.claude.json`, file credentials, and the macOS Keychain entry follow this directory. Managed settings still apply. Do not change the normal `~/.claude` installation.

Clear inherited `ANTHROPIC_*`, `CLAUDE_CODE_USE_*`, and `CLAUDE_CODE_OAUTH_TOKEN` variables in the child process. They can route to a gateway or take precedence over subscription login. Clear `CLAUDECODE` when launching from a parent Claude session. A clean working directory avoids project settings; account isolation is not an OS sandbox.

Use the wrapper with `auth login` for interactive login and `auth status` for JSON inspection. Require `authMethod: "claude.ai"` before a trigger. A successful CLI exit or an `OK` response does not prove subscription usage. Confirm the account identity and subscription method without exposing secrets.

For a minimal ping, current flags are:

```sh
claude -p 'OK' --model haiku --system-prompt 'Reply only with OK' \
  --tools '' --strict-mcp-config --max-turns 1 --no-session-persistence
```

Resolve the model against the account's available subscription models. `--system-prompt` replaces base instructions; it is not a guarantee that every other instruction source disappears. Do not install plugins, MCP servers, or hooks in these dedicated profiles. Do not use `--bare`: it ignores subscription OAuth and the Keychain.

### Experimental quota lookup

The Agent SDK documents `usage_report.rate_limits.limits[]`, with `kind`, `percent`, `resets_at`, and `is_active`. The proposed CLI bridge is `-p /usage --output-format stream-json --verbose`. This bridge has not been verified; treat absent/unparseable data as unknown. A `kind: "session"` row is the candidate session window. Confirm that the installed CLI handles `/usage` locally before relying on it; otherwise use the dashboard rather than accidentally submitting it as a model prompt.

Interactive statusline data has a separate schema: `rate_limits.five_hour.used_percentage` and `resets_at` in Unix seconds. It appears after an API response and is not a standalone polling API. `auth status` does not report quota. Do not scrape credentials or use private usage endpoints as a fallback.

Sources:
- [Authentication and multiple accounts](https://code.claude.com/docs/en/iam)
- [CLI reference](https://code.claude.com/docs/en/cli-reference)
- [Headless mode](https://code.claude.com/docs/en/headless)
- [Statusline schema](https://code.claude.com/docs/en/statusline)
- [SDK usage report](https://code.claude.com/docs/en/agent-sdk/typescript)
- [Usage-window explanation](https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work)

## Codex profiles

Set `CODEX_HOME` to the profile directory. Set `cli_auth_credentials_store = "file"` explicitly for login, so scheduled jobs use the profile's `auth.json`. The researched default is file-based storage; keyring storage is also keyed by canonical home path. MCP OAuth credentials are a separate store and are not necessarily isolated this way; do not configure MCP for these profiles.

Clear `CODEX_API_KEY`, `CODEX_ACCESS_TOKEN`, `OPENAI_API_KEY`, and `OPENAI_BASE_URL` in the child environment. `CODEX_API_KEY` and `CODEX_ACCESS_TOKEN` can override saved login. A separate home avoids custom provider and endpoint settings in the user's normal config. Managed configuration may still apply.

Login with the profile wrapper and `login`, or `login --device-auth` if supported and enabled for the account. Check `login status` for ChatGPT subscription login, not merely exit code zero. `auth.json` existence alone is insufficient: API keys can also be stored there. Keep credentials private; never display the file.

A current minimal invocation is:

```sh
codex exec --ignore-user-config --skip-git-repo-check --ephemeral -s read-only \
  -m '<verified-small-model>' -c 'model_instructions_file="<absolute-ok-file>"' \
  'Reply only with OK'
```

The base-instruction override file contains only `Reply only with OK`. Check model availability and flags locally instead of baking a subscription plan or model name into the workflow. Avoid unnecessary reasoning settings that the chosen model may reject.

### Quota lookup

The documented app-server protocol supports `account/rateLimits/read`. Start the profile's `codex app-server`, exchange `initialize` and `initialized`, then send the read request. Inspect `rateLimits` and `rateLimitsByLimitId`; a window with `windowDurationMins == 300` is the five-hour candidate. Window fields include `usedPercent` and `resetsAt` (Unix seconds). Include `experimentalApi` capability only when the installed protocol requires it.

The server answers asynchronously and exits once stdin closes, so keep stdin open until the reply with the request's id arrives; piping the messages in and waiting for exit returns nothing. A window that has not started reports `usedPercent: 0` with `resetsAt` at now plus the window length, so a future reset alone does not mean an active window. Both behaviours were observed on codex-cli 0.166.0 on 2026-12-07.

This is a backend usage read, not a model turn. That it does not start a usage window is inferred, not explicitly promised. `codex exec --json` reports token usage, not this quota. Historical session logs can be stale; do not use them as a current snapshot.

Sources:
- [Authentication](https://learn.chatgpt.com/docs/auth)
- [Configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference)
- [App-server protocol](https://learn.chatgpt.com/docs/app-server)
- [Pricing and current plans](https://learn.chatgpt.com/docs/pricing)
- [Usage-window explanation](https://help.openai.com/articles/20001516)
- [Codex source](https://github.com/openai/codex/tree/main/codex-rs)

## Failure boundaries

Usage reads should be sparse. Unknown usage is not zero usage. A quota-read failure may fall back to a ping only after authentication succeeds; an authentication failure must stop the ping. Record reset time only when observed, not as `now + 5h` after every response. Existing active windows, unavailable models, expired logins, weekly exhaustion, and enabled paid overage can defeat the expected schedule. Confirm actual reset times in the account dashboard after the user's first approved trigger.
