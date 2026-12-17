# omarchy-devin-hud

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Omarchy](https://img.shields.io/badge/Omarchy-plugin-6C71C4.svg)](https://omarchy.org)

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

## Usage

- `omarchy-devin-hud --format waybar` — Waybar JSON with `normal` / `warning` / `critical` classes and a hover tooltip.
- `omarchy-devin-hud --format tmux` — tmux status-line text with colour coding.
- `DevinHud.qml` — Omarchy Quattro / Quickshell widget (entry point named in `manifest.json`).
- `./uninstall.sh` — remove the installed binary and hook.

The hook (`hooks/devin-hud-hook.py`) records Devin CLI context usage; the HUD falls back to a read-only read of Devin CLI's `sessions.db` when hook state is unavailable.

## Tests

```bash
python3 -m unittest discover -s tests -v
```

There is currently no CI workflow in this repository; tests are run locally (see above).

## Documentation

This repository does not have a GitHub wiki yet. Seed pages matching the standard wiki structure are kept in [`wiki/`](wiki/) (`Home`, `Architecture`, `Setup-and-Build`, `Usage-and-FAQ`, `AI-Lessons-Learned`, `_Sidebar`) ready to copy into the wiki once it is created:

- [Wiki seed: Home](wiki/Home.md)
- [Wiki seed: AI & Agent Lessons Learned](wiki/AI-Lessons-Learned.md)

Part of Brian Ward's open learning lab at [sumoward.github.io](https://sumoward.github.io).

## Contributing & security

See [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md), and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). Bug reports and feature requests: please use the issue templates.

## Licence

[MIT](LICENSE) © Brian Ward. (`manifest.json` already declared `"license": "MIT"`; the `LICENSE` file itself was added during repository standardisation.)

## Styling

Financial Times look and feel: salmon paper (`#fff1e5`), dark ink (`#33302e`), claret (`#990f3d`) and teal (`#0d7680`) accents, clean rules and serif display headings. Status colours for warnings/errors are retained. Preview images may need recapture on Omarchy to reflect the current styling.
