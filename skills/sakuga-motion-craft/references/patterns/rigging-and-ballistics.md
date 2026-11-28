# SVG Rigging, Ballistics & Dual-Track Motion

Techniques integrated from `vibe-svgs/svg-mascot-animator` (`SKILL.md` & `references/physics.md`).

## 1. Nested Transform Stack (One Owner Per Concern)

Never mix `translate`, `rotate`, and `scale` on the same element/group when animating:
- Nest outermost-to-innermost: `translateX` -> `translateY` -> `rotate` -> `scale` -> artwork.
- Use `transform-box: fill-box` with explicit `transform-origin` (`50% 100%` for ground squash, `50% 50%` for spin).
- **Single-path vs Split-rig**: A single compound `<path>` (like pixel marks) cannot articulate limbs independently — drive motion at body level + external props/VFX, or split parts into named `<g>` groups first.

## 2. Ballistics, Restitution & Coupled Contact Shadow

- **Gravity check**: `g = 8h / T²` (apex `h` in airtime `T`). Below ~500 units/s² feels floaty. Athletic jump = ~2x body height; cartoon = ~6x.
- **Flight laws**: Horizontal travel (`x`) and air spin (`rotate`) are linear during flight; only `y` accelerates.
- **Bounces (Restitution `e`)**: Each rebound apex scales by `e²` and airtime by `e` (`e = 0.55..0.70` rigid, `0.30` soft heavy).
- **Contact shadow**: Always derive shadow `scaleX` and opacity from the body's height `y` (never an independent curve).

## 3. Velocity-Tied Squash & Stretch (`preserve`)

- Crouch anticipation: `sy = 0.78..0.84`; launch stretch: `sy = 1.18..1.25`; contact squash: `sy = 0.68..0.75`.
- Strict `sx = 1/sy` (`preserve = 1.0`) melts blocky/rigid shapes. Use `preserve ≈ 0.55` for balanced mascots and `0.2` for rigid/pixel geometry.

## 4. Two Delivery Tracks

- **Runtime UI Track**: Drive interactively with `scripts/core.js` (`Spring`, `squashy`, `later`, canvas VFX).
- **Static `<img>` / README Track**: When JS cannot run, sample parabolas (`y = -4h·u(1-u)`), springs, or harmonics at 8–9+ points with `linear` interpolation between samples in CSS `@keyframes`, plus `@media (prefers-reduced-motion: reduce)`.
