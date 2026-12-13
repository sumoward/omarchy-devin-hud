#!/usr/bin/env bash
set -euo pipefail

PREFIX="${HOME}/.local"
mkdir -p "${PREFIX}/bin" "${HOME}/.config/devin/hooks"

install -m 0755 bin/omarchy-devin-hud "${PREFIX}/bin/omarchy-devin-hud"
install -m 0755 hooks/devin-hud-hook.py "${HOME}/.config/devin/hooks/devin-hud-hook.py"

echo "Installed omarchy-devin-hud -> ${PREFIX}/bin/omarchy-devin-hud"
echo "Installed hook -> ${HOME}/.config/devin/hooks/devin-hud-hook.py"
echo "Add Waybar module or tmux status-right snippet from README.md."
