# Margin Budget and Clip Audit

4:5 and 9:16 compositions fail most often when layouts are built from arbitrary coordinates and checked only at the end. Plan the margin budget before placing the first element, then run `clip-audit.js` before any delivery.

## 1. Margin Budget First

Write the margin budget for the delivery aspect ratio at the top of the composition config:

- **4:5 (1080 x 1350)**: reserve at least `48` to `66 px` on left and right (`x` from `66` to `1014`). Keep non-hero copy at least `48 px` from top and bottom edges.
- **9:16 (1080 x 1920)**: reserve top `170 px`, bottom `384 px`, and right `162 px` for platform UI overlays.
- **Card strips and carousels**: spacing between adjacent cards must exceed `half frame width + half card width` (for example, `900 px` spacing for `520 px` cards in a `1080 px` frame) so neighbouring cards never peek at the frame edges.
- **Camera push-ins**: either keep a header fully inside the safe zone or push far enough that it exits completely. Never stop a zoom with a header half cropped at the frame edge.

## 2. Automated Clip Audit

Run the Playwright clip auditor from `skills/motion-director/scripts/clip-audit.js` against any page exposing `window.seek(t)` and `window.DURATION`:

```bash
node skills/motion-director/scripts/clip-audit.js http://127.0.0.1:8768/index.html \
  --width 1080 --height 1350 --step 0.1 --min 0.3 --safe 48
```

What it catches:
- Persistent text clipping by the frame (`#wrap` or viewport) or any `overflow: hidden` / `clip` ancestor lasting at least `--min` seconds.
- Safe-margin warnings (`--safe 48`) when visible text sits closer than `48 px` to any frame edge.
- Transient mask rises shorter than `--min` seconds are ignored so intentional entrance animations do not false-positive.
- Intentional edge crops opt out explicitly in DOM with `data-crop="intentional"`.

## 3. Non-Text Shapes

`clip-audit.js` measures text glyph boxes only. Shapes, cards, and props without text still require a bordered contact sheet (`1 fps` or `2 fps` tiled grid with a visible border per tile) to verify no prop is accidentally clipped at the frame edge.
