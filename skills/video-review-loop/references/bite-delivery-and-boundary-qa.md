# Bite-by-Bite Delivery and Boundary QA

Large motion films (30 to 120 seconds) should never be built and reviewed in one monolithic pass. Deliver in 10 to 18 second bites ending on natural voiceover pauses, and inspect boundary frames before every render.

## 1. Bite-by-Bite Production Cadence

1. **Split by natural VO pauses**: each bite covers `10` to `18` seconds and ends on a clean breath or pause.
2. **Hold the join frame**: the last frame of bite `N` must match the first frame of bite `N+1` in layout and camera state.
3. **Deliver three artifacts per bite**:
   - Master render (pro-quality bitrate, `-14 LUFS`, `TP <= -1.25 dBTP`).
   - Preview render under `15 MB` (for example `CRF 24` at `864 x 1080`) for fast review.
   - `2` to `3` timestamped review questions (for example `13.0 to 14.0s: is the counter pace right?`).
4. **Verify untouched chunks with SSIM**: after fixing a late bite, compare the first `N` seconds of the new master against the approved master using FFmpeg `ssim` so only the modified chunk differs.

## 2. Boundary-Frame Inspection

Mid-move beauty frames hide most defects. Always inspect:

- **First and last 3 frames** of every move and every scene transition.
- **Dense contact sheets**: render `2 fps` (`fps=2,scale=216:270,tile=10x8`) for full-film pacing and `6` to `10 fps` sheets for fast sequences, then inspect full-resolution crops of every suspect hold frame.
- **Seek-every-0.25s page-error check**: run a fast headless pass across the full duration to confirm zero `pageerror` exceptions before spending time on a final render.

## 3. Four Recurring Worker Defect Classes

When delegating scene modules to coding agents or parallel workers, include these four defect classes as explicit acceptance checks:

1. **Anatomical and physical plausibility**: props, headphones, hands, and food must not intersect faces, mouths, or hero objects. Moving props must arc around bodies rather than lerping straight through silhouettes.
2. **Edges and clipping**: check heads, Arabic letter dots, descenders, and card edges against frame bounds.
3. **End-of-move residue**: retracting logos or shrinking shapes leave 1 px slivers unless culled below `2 px`. Exit animations must finish `0.02 s` before the next headline enters.
4. **Layer visibility and 3D filter traps**:
   - Hide inactive containers with `display: none`, never `visibility: hidden` (children with `visibility: visible` leak through).
   - Give every scene layer its own explicit background so a whip pan never flashes the bare stage color.
   - Never use CSS `preserve-3d` flips inside a parent carrying an SVG `filter` (such as motion blur), as it mirrors the back face. Use a `scaleY` flip with a front/back swap at the midpoint instead.
   - Use opaque card backgrounds in stacked notification lists so older cards do not bleed through.
