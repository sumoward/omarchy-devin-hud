# Contributing to omarchy-devin-hud

Thanks for your interest in contributing. 

## Getting started

```bash
chmod +x install.sh uninstall.sh bin/omarchy-devin-hud hooks/devin-hud-hook.py
./install.sh
```

See the README for wiring up the Devin CLI hook, Waybar module, and tmux status line.

## Making changes

1. Fork the repository and create a feature branch.
2. Make focused changes; avoid unrelated reformatting.
3. Run the checks before opening a pull request:

```bash
python3 -m unittest discover -s tests -v
```

4. Open a pull request describing what changed and how you verified it. Screenshots are welcome for UI changes.
5. For bugs and feature requests, please use the issue templates.

## Code style

Match the style of the surrounding code. Keep pure logic separate from platform/UI code where the project already does so, and add or update tests for behaviour changes.

## Licence

By contributing, you agree that your contributions will be licensed under the [MIT Licence](LICENSE).
