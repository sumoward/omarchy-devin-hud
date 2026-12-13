# omarchy-devin-hud

Persistent Omarchy Waybar / Quickshell and tmux HUD showing live Devin CLI context window usage and quota (addresses [CognitionAI/devin-cli#60](https://github.com/CognitionAI/devin-cli/issues/60) and [pingdotgg/t3code#35051](https://github.com/pingdotgg/t3code/discussions/35051)).

## Features

- **Waybar JSON output** (`--format waybar`) with `normal` / `warning` (>=75% context or <=30% quota) / `critical` (>=90% context or <=15% quota) CSS classes and rich hover tooltip.
- **tmux status-line output** (`--format tmux`) with automatic color coding.
- **Omarchy Quattro / Quickshell widget** (`DevinHud.qml`).
- **Devin CLI lifecycle hook** (`hooks/devin-hud-hook.py`) capturing `context_usage_percent`, `context_tokens`, `context_window_size`, `model`, and active project directory, with read-only fallback to Devin CLI's `sessions.db`.

## Install

```bash
chmod +x install.sh uninstall.sh bin/omarchy-devin-hud hooks/devin-hud-hook.py
./install.sh
```

### Wire up the Devin CLI hook (`~/.config/devin/config.json`)

```json
{
  "hooks": {
    "post_tool": [
      { "command": "~/.config/devin/hooks/devin-hud-hook.py" }
    ],
    "post_compact": [
      { "command": "~/.config/devin/hooks/devin-hud-hook.py" }
    ]
  }
}
```

### Waybar module (`~/.config/waybar/config.jsonc`)

```json
"custom/devin-hud": {
  "exec": "omarchy-devin-hud --format waybar",
  "return-type": "json",
  "interval": 3
}
```

### tmux (`~/.tmux.conf`)

```tmux
set -g status-right '#(omarchy-devin-hud --format tmux) %H:%M'
```
