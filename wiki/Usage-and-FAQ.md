# Usage and FAQ

## What do the colours/classes mean?

- `normal` — context and quota are comfortably within limits.
- `warning` — context usage >=75% or remaining quota <=30%.
- `critical` — context usage >=90% or remaining quota <=15%.

Waybar output carries these as CSS classes with a rich hover tooltip; tmux output uses automatic colour coding.

## What if the hook has not run?

The HUD falls back to a read-only read of Devin CLI's `sessions.db`.

## How do I uninstall?

```bash
./uninstall.sh
```

Then remove the Waybar module / tmux `status-right` snippet and the Devin CLI hook entries you added.
