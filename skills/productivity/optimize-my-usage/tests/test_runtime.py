import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

RUNTIME = Path(__file__).parents[1] / "assets" / "runtime.py"
spec = importlib.util.spec_from_file_location("oms_runtime", RUNTIME)
runtime = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = runtime
assert spec.loader is not None
spec.loader.exec_module(runtime)


class RuntimeTests(unittest.TestCase):
    def setUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        self.root = Path(self.tempdir.name)
        self.profile = {
            "name": "claude-work",
            "agent": "claude",
            "executable": "/absolute/fake-claude",
            "model": "unused",
            "schedules": [{"time": "09:00", "days": [1]}],
            "timezone": "UTC",
        }
        self.config = {"profiles": [self.profile], "max_lateness_minutes": 60}
        (self.root / "config.json").write_text(json.dumps(self.config), encoding="utf-8")

    def tearDown(self):
        self.tempdir.cleanup()

    def completed(self, code=0, stdout="", stderr=""):
        return subprocess.CompletedProcess([], code, stdout, stderr)

    def test_profile_invocation_isolated_environment_and_home(self):
        with patch.dict(os.environ, {
            "ANTHROPIC_API_KEY": "parent-secret",
            "CLAUDE_CODE_USE_BEDROCK": "1",
            "CLAUDE_CODE_OAUTH_TOKEN": "token",
            "CODEX_API_KEY": "key",
            "CODEX_ACCESS_TOKEN": "access",
            "OPENAI_API_KEY": "openai",
            "OPENAI_BASE_URL": "https://example.invalid",
            "CLAUDECODE": "nested",
        }, clear=True), patch.object(runtime.subprocess, "run", return_value=self.completed()) as run:
            self.assertEqual(runtime.invoke_profile(self.root, self.profile, ["--version"]), 0)
        command = run.call_args.args[0]
        kwargs = run.call_args.kwargs
        self.assertEqual(command, ["/absolute/fake-claude", "--version"])
        self.assertEqual(kwargs["cwd"], str(self.root / "claude-work"))
        self.assertEqual(kwargs["env"]["CLAUDE_CONFIG_DIR"], str(self.root / "claude-work"))
        for key in ("ANTHROPIC_API_KEY", "CLAUDE_CODE_USE_BEDROCK", "CLAUDE_CODE_OAUTH_TOKEN", "CODEX_API_KEY", "CODEX_ACCESS_TOKEN", "OPENAI_API_KEY", "OPENAI_BASE_URL"):
            self.assertNotIn(key, kwargs["env"])
        if os.name != "nt":
            self.assertNotIn("CLAUDECODE", kwargs["env"])

    def test_invalid_profile_path_and_name_are_rejected(self):
        bad = dict(self.profile, name="claude_BAD", executable="relative/claude")
        with self.assertRaises(runtime.RuntimeErrorMessage):
            runtime.validate_name(bad["name"], bad["agent"])
        self.config["profiles"] = [bad]
        (self.root / "config.json").write_text(json.dumps(self.config), encoding="utf-8")
        with self.assertRaises(runtime.RuntimeErrorMessage):
            runtime.load_config(self.root)

    def test_latest_occurrence_uses_profile_timezone(self):
        profile = dict(self.profile, timezone="America/Los_Angeles")
        now = datetime(2025, 1, 6, 18, 0, tzinfo=timezone.utc)  # Monday 10:00 PST
        self.assertEqual(
            runtime.latest_occurrence(profile, now),
            datetime(2025, 1, 6, 17, 0, tzinfo=timezone.utc),
        )

    def test_late_trigger_skips_without_subprocess(self):
        now = datetime(2025, 1, 6, 11, 0, tzinfo=timezone.utc)
        with patch.object(runtime, "run_capture") as run:
            self.assertEqual(runtime.trigger(self.root, self.config, self.profile, now), 0)
        run.assert_not_called()
        self.assertEqual(runtime.last_event(self.root, "claude-work")["outcome"], "skipped-late")

    def test_unknown_quota_runs_ping_after_authentication(self):
        now = datetime(2025, 1, 6, 9, 5, tzinfo=timezone.utc)
        with patch.object(runtime, "authenticated", return_value=True), patch.object(runtime, "quota_for", return_value=runtime.Quota("unknown")), patch.object(runtime, "ping", return_value=0) as ping:
            self.assertEqual(runtime.trigger(self.root, self.config, self.profile, now), 0)
        ping.assert_called_once_with(self.root, self.profile)
        event = runtime.last_event(self.root, "claude-work")
        self.assertEqual(event["outcome"], "pinged")
        self.assertEqual(event["quota"], "unknown")

    def test_known_active_quota_skips_ping_but_expired_does_not(self):
        now = datetime(2025, 1, 6, 9, 5, tzinfo=timezone.utc)
        active = runtime.Quota("active", 10, datetime(2025, 1, 6, 10, 0, tzinfo=timezone.utc))
        with patch.object(runtime, "authenticated", return_value=True), patch.object(runtime, "quota_for", return_value=active), patch.object(runtime, "ping") as ping:
            self.assertEqual(runtime.trigger(self.root, self.config, self.profile, now), 0)
        ping.assert_not_called()
        self.assertEqual(runtime.last_event(self.root, "claude-work")["outcome"], "skipped-active-quota")
        expired = runtime.Quota("inactive", 10, datetime(2025, 1, 6, 8, 0, tzinfo=timezone.utc))
        with patch.object(runtime, "authenticated", return_value=True), patch.object(runtime, "quota_for", return_value=expired), patch.object(runtime, "ping", return_value=7):
            self.assertEqual(runtime.trigger(self.root, self.config, self.profile, now), 7)
        event = runtime.last_event(self.root, "claude-work")
        self.assertEqual(event["outcome"], "failed")
        self.assertEqual(event["exit_code"], 7)

    def test_quota_parser_needs_future_reset_and_available_window(self):
        now = datetime(2025, 1, 6, 9, 0, tzinfo=timezone.utc)
        self.assertEqual(
            runtime.quota_from_document({"windowDurationMins": 300, "usedPercent": 10, "resetsAt": "2025-01-06T08:00:00Z"}, now).state,
            "inactive",
        )
        self.assertEqual(
            runtime.quota_from_document({"windowDurationMins": 300, "usedPercent": 100, "resetsAt": "2025-01-06T10:00:00Z"}, now).state,
            "active",
        )

    def test_unused_window_with_future_reset_is_not_started(self):
        # Codex reports an unstarted window as 0% used with a reset of now + 5h.
        now = datetime(2025, 1, 6, 9, 0, tzinfo=timezone.utc)
        document = {"windowDurationMins": 300, "usedPercent": 0, "resetsAt": "2025-01-06T14:00:00Z"}
        self.assertEqual(runtime.quota_from_document(document, now).state, "inactive")

    def test_codex_quota_waits_for_a_reply_sent_after_stdin_closes(self):
        # codex app-server answers asynchronously and exits as soon as stdin closes.
        profile = dict(self.profile, name="codex-work", agent="codex")
        fake = self.root / "fake-codex"
        fake.write_text(
            "#!" + sys.executable + "\n"
            "import json, sys, threading, time\n"
            "def reply():\n"
            "    time.sleep(0.3)\n"
            "    window = {'usedPercent': 40, 'windowDurationMins': 300, 'resetsAt': 4102444800}\n"
            "    print(json.dumps({'id': 2, 'result': {'rateLimits': {'primary': window}}}), flush=True)\n"
            "for line in sys.stdin:\n"
            "    if json.loads(line).get('id') == 2:\n"
            "        threading.Thread(target=reply, daemon=True).start()\n"
            "sys.exit(0)\n",
            encoding="utf-8",
        )
        fake.chmod(0o700)
        profile["executable"] = str(fake)
        quota = runtime.codex_quota(self.root, profile, datetime(2025, 1, 6, 9, 0, tzinfo=timezone.utc))
        self.assertEqual(quota.state, "active")
        self.assertEqual(quota.used_percent, 40)

    def test_weekly_window_is_not_a_session_window(self):
        now = datetime(2025, 1, 6, 9, 0, tzinfo=timezone.utc)
        document = {"kind": "weekly_all", "percent": 10, "resets_at": "2025-01-10T10:00:00Z"}
        self.assertEqual(runtime.quota_from_document(document, now).state, "unknown")
        document["kind"] = "session"
        self.assertEqual(runtime.quota_from_document(document, now).state, "active")

    def test_claude_usage_is_opt_in(self):
        with patch.object(runtime, "run_capture") as run:
            self.assertEqual(runtime.claude_quota(self.root, self.profile, runtime.now_utc()).state, "unknown")
        run.assert_not_called()

    def test_authentication_fails_closed(self):
        with patch.object(runtime, "run_capture", return_value=self.completed(stdout='{"authMethod":"api_key","email":"claude.ai"}')):
            self.assertFalse(runtime.authenticated(self.root, self.profile))
        with patch.object(runtime, "run_capture", return_value=self.completed(stdout='{"authMethod":"claude.ai","loggedIn":true}')):
            self.assertTrue(runtime.authenticated(self.root, self.profile))


if __name__ == "__main__":
    unittest.main()
