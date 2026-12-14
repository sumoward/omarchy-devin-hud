# Architecture

`omarchy-devin-hud` has three parts, as laid out in the repository:

| Path | Responsibility |
| --- | --- |
| `hooks/devin-hud-hook.py` | Devin CLI lifecycle hook capturing `context_usage_percent`, `context_tokens`, `context_window_size`, `model`, and active project directory |
| `bin/omarchy-devin-hud` | Reads hook state (with a read-only fallback to Devin CLI's `sessions.db`) and renders `--format waybar` JSON or `--format tmux` status-line text |
| `DevinHud.qml` | Omarchy Quattro / Quickshell widget (the `entry` in `manifest.json`) |
| `install.sh` / `uninstall.sh` | Install/remove the binary (`~/.local/bin`) and hook (`~/.config/devin/hooks/`) |
| `tests/test_hud.py` | `unittest` suite covering hook state, warning/critical severity, Waybar/tmux formatting, and the `sessions.db` fallback |

Severity: `warning` at >=75% context or <=30% quota; `critical` at >=90% context or <=15% quota.
