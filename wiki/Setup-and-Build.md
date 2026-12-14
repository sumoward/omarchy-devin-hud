# Setup and Build

## Install

```bash
chmod +x install.sh uninstall.sh bin/omarchy-devin-hud hooks/devin-hud-hook.py
./install.sh
```

This installs `omarchy-devin-hud` to `~/.local/bin` and the hook to `~/.config/devin/hooks/devin-hud-hook.py`.

## Wire up the Devin CLI hook (`~/.config/devin/config.json`)

```json
{
  "hooks": {
    "post_tool": [{ "command": "~/.config/devin/hooks/devin-hud-hook.py" }],
    "post_compact": [{ "command": "~/.config/devin/hooks/devin-hud-hook.py" }]
  }
}
```

## Waybar module (`~/.config/waybar/config.jsonc`)

```json
"custom/devin-hud": {
  "exec": "omarchy-devin-hud --format waybar",
  "return-type": "json",
  "interval": 3
}
```

## tmux (`~/.tmux.conf`)

```tmux
set -g status-right '#(omarchy-devin-hud --format tmux) %H:%M'
```

## Tests

```bash
python3 -m unittest discover -s tests -v
```
