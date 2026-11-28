# Physics & 4-Beat Choreography

Grounded in `core.js`, `button/button.js`, and `hold-button/hold-button.js`.

## Spring Tuning

- **Snappy UI pop**: `new Spring(0, 420, 14)` (fast rise, crisp 1-2 bounce settle).
- **Heavy jump / mascot leap**: `new Spring(0, 360, 14)` with initial velocity `jump.v = 120..160`.
- **Speech bubble / badge**: `new Spring(0, 460, 14)` driving `scale(var(--pop))` and `translateY`.
- **Press squash**: `squashy(btn, { low: 0.5..0.72, wide: 0.16..0.3 })` — step in `frame(dt)`.

## Coordinating Multi-Beat Actions

- Use a `this.seq` counter incremented on each trigger so stale `later(ms, fn)` callbacks abort (`if (n !== this.seq) return;`).
- For **hold/charge** controls (`hold-button/hold-button.js`):
  - Track normalized progress `this.p` (`0..1`) in `frame(dt)`.
  - Fire tension beats at thresholds (`0.22`, `0.46`, `0.74`) with `wob`, `puff`, and `gogo` (`life: 0.42` so it clears before the final hit).
  - Apply micro-tremor on an outer wrapper (`--jx`, `--jy`) so it never fights `squashy`'s `transform` on `<button>`.
- For **combo** triggers (`mascot/mascot.js`): compare `performance.now() - this.lastTap < 800` to escalate from normal (`pon` + `kira`) to hyper (`burst` + `shards` + `don`).
