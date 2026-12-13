#!/usr/bin/env python3
"""Devin CLI lifecycle hook that persists live context usage to ~/.cache/devin/hud-state.json."""

from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path


def state_path() -> Path:
    xdg = os.environ.get("XDG_CACHE_HOME")
    base = Path(xdg).expanduser() if xdg else Path.home() / ".cache"
    return base / "devin" / "hud-state.json"


def update_from_payload(payload: dict, dest: Path) -> dict:
    dest.parent.mkdir(parents=True, exist_ok=True)
    current: dict = {}
    if dest.exists():
        try:
            current = json.loads(dest.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            current = {}

    fields = (
        "session_id",
        "model",
        "cwd",
        "project_dir",
        "context_usage_percent",
        "context_tokens",
        "context_window_size",
        "daily_quota_remaining_percent",
        "weekly_quota_remaining_percent",
        "acu_consumed",
        "acu_limit",
    )
    for key in fields:
        if key in payload and payload[key] is not None:
            current[key] = payload[key]

    cwd = payload.get("project_dir") or payload.get("cwd") or current.get("cwd")
    if cwd:
        current["cwd"] = cwd
        current["project"] = Path(cwd).name
    current["updated_at"] = time.time()

    tmp = dest.with_suffix(".tmp")
    tmp.write_text(json.dumps(current, indent=2) + "\n", encoding="utf-8")
    tmp.replace(dest)
    return current


def main() -> int:
    raw = sys.stdin.read().strip()
    if not raw:
        return 0
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        return 0
    if isinstance(payload, dict):
        update_from_payload(payload, state_path())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
