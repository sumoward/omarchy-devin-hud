from __future__ import annotations

import importlib.machinery
import importlib.util
import json
import sqlite3
import tempfile
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _load_module(name: str, path: Path):
    loader = importlib.machinery.SourceFileLoader(name, str(path))
    spec = importlib.util.spec_from_loader(name, loader)
    mod = importlib.util.module_from_spec(spec)
    loader.exec_module(mod)
    return mod


hud = _load_module("omarchy_devin_hud", ROOT / "bin" / "omarchy-devin-hud")
hook = _load_module("devin_hud_hook", ROOT / "hooks" / "devin-hud-hook.py")


class TestOmarchyDevinHud(unittest.TestCase):
    def test_hook_and_waybar_warning_and_critical(self) -> None:
        now = time.time()
        with tempfile.TemporaryDirectory() as td:
            d = Path(td)
            hud_state = d / "hud-state.json"
            quota_state = d / "quota-state.json"
            db = d / "sessions.db"

            hook.update_from_payload(
                {
                    "session_id": "sess-1",
                    "model": "swe-2-1-max",
                    "cwd": "/home/brian/repos/my-app",
                    "context_tokens": 160000,
                    "context_window_size": 200000,
                },
                hud_state,
            )
            quota_state.write_text(
                json.dumps({"daily_quota_remaining_percent": 65, "weekly_quota_remaining_percent": 80}),
                encoding="utf-8",
            )

            st = hud.collect_state(hud_state, quota_state, db, now_unix=now + 5)
            self.assertTrue(st["active"])
            self.assertEqual(st["severity"], "warning")
            self.assertEqual(st["context_usage_percent"], 80.0)
            wb = hud.format_waybar(st)
            self.assertEqual(wb["class"], "warning")
            self.assertIn("ctx 80%", wb["text"])
            self.assertIn("Q 65%", wb["text"])
            self.assertIn("my-app", wb["text"])

            tmux = hud.format_tmux(st)
            self.assertIn("colour214", tmux)

            # Critical when context >= 90%
            hook.update_from_payload({"context_usage_percent": 94.0}, hud_state)
            st2 = hud.collect_state(hud_state, quota_state, db, now_unix=now + 10)
            self.assertEqual(st2["severity"], "critical")

    def test_fallback_to_sessions_db(self) -> None:
        now = int(time.time())
        with tempfile.TemporaryDirectory() as td:
            d = Path(td)
            db = d / "sessions.db"
            conn = sqlite3.connect(str(db))
            conn.execute(
                """
                CREATE TABLE sessions (
                    id TEXT PRIMARY KEY,
                    working_directory TEXT NOT NULL,
                    model TEXT NOT NULL,
                    agent_mode TEXT NOT NULL,
                    title TEXT,
                    last_activity_at INTEGER NOT NULL,
                    hidden INTEGER NOT NULL DEFAULT 0
                )
                """
            )
            conn.execute(
                "INSERT INTO sessions VALUES ('s1', '/work/demo-repo', 'swe-2-1', 'normal', 'Fix bug', ?, 0)",
                (now,),
            )
            conn.commit()
            conn.close()

            st = hud.collect_state(d / "missing.json", d / "missing-q.json", db, now_unix=now + 15)
            self.assertTrue(st["active"])
            self.assertEqual(st["project"], "demo-repo")
            self.assertEqual(st["model"], "swe-2-1")


if __name__ == "__main__":
    unittest.main()
