---
name: sakuga-motion-craft
description: >
  Build high-craft, physics-driven interactive UI controls, mascots, and SVG animations
  across any visual shape or cultural style (Japanese anime/manga, Arabic geometric/calligraphy,
  Retro Pixel/Arcade, Pop-Art Comic, Swiss Brutalist) using spring physics, 4-beat choreography,
  and ballistics. Use when creating or animating custom UI controls, mascots, micro-interactions,
  or SVG stories. Do NOT use for backend APIs, database queries, or static non-animated layouts.
---

# Sakuga Motion Craft

> Physics-driven UI controls, mascots, and SVG stories in any shape or cultural aesthetic.

## Why This Skill Is Needed

Without this skill, agents default to generic CSS `ease-in-out` transitions, `setTimeout` timers that cannot be stepped frame-by-frame, `opacity` fade-outs that feel weightless, single-group `transform` collisions, and rigid `1/sy` scaling that melts pixel or blocky mascots.

## Target State

Every generated control or mascot separates **universal spring/ballistic physics** from **swappable cultural skinning**, runs on a deterministic clock (`later()`), preserves real semantic/accessible DOM controls (`prefers-reduced-motion` safe), and passes frame-by-frame visual inspection.

## Track & Tool Router

| Context | Engine & Script | Output |
|---|---|---|
| Inspect SVG rig / pivots | `scripts/inspect_svg.py` | ViewBox, bbox, path count & pivots |
| Interactive Web UI / Controls / Mascots | `scripts/core.js` (`Spring`, `squashy`, `Base`, canvas VFX) | Standalone `<sakuga-*>` custom element |
| Static `<img>` / README / Badge SVG | `scripts/physics.py` + `scripts/check_asset.py` | Self-contained animated `.svg` |
| Custom Cultural SFX / Lettering | `scripts/trace.py` (Potrace) -> `WORDS` | Traced 2-tone SVG path lettering |
| Visual & Input QA (Required before done) | `scripts/look.mjs`, `scripts/test.mjs`, `scripts/shot.mjs` | Frame sheet, touch/key tests, screenshots |

## The 4-Beat Reaction Contract

1. **Anticipation**: Compress/charge on press or hold (`squashy`, `wob`, outer-wrapper `--jx/--jy` tremor).
2. **Hit**: Instant state change + 1-frame impact (`.inv` invert, `burst` on `backLayer()`, `slash`, `shards`, cultural SFX).
3. **Follow-Through**: `Spring` overshoot + drifting secondary motion (`puff`, `donut`, `lines`, `ticks`).
4. **Settle**: Return to rest, and exit effects by **shrinking or thinning**, never by fading opacity.

## Non-Negotiable Quality Gates

- **Real Controls**: Native `<button>`, `<input>`, or `role="switch"` in Shadow DOM, keeping keyboard (`Space`/`Enter`) and `prefers-reduced-motion` intact.
- **Deterministic Clock**: Always use `later(ms, fn)`, never `setTimeout`.
- **One Transform Owner**: Nest `translateX -> translateY -> rotate -> scale`, and couple contact shadow to height `y`.
- **No Label Obstruction**: Place `sfx` beside or clear of speech bubbles and labels.
- **Template & Examples**: Start from `assets/starter.html`, or reference `examples/` (`hold-button/`, `mascot/`, `claude-mascot/`, `claude-code/`).

## Pattern References

- [Physics & 4-Beat Choreography](references/patterns/physics-and-beats.md)
- [Adapting Shapes & Cultural Styles](references/patterns/cultural-skins-and-shapes.md)
- [SVG Rigging, Ballistics & Dual-Track Motion](references/patterns/rigging-and-ballistics.md)
