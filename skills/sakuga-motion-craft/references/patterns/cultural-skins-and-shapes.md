# Adapting Shapes & Cultural Styles

Grounded in `claude-mascot/claude-mascot.js`, `claude-code/claude-code.js`, and `tools/trace.py`.

## 1. Swapping Cultural Aesthetics via `--sk-*` & `P`

Every control inherits `--sk-card`, `--sk-ink`, `--sk-soft`, `--sk-acc`, `--sk-bw`, `--sk-r`, `--sk-sh`:
- **Japanese Anime / Manga**: `#fff` paper, `#1d1a4a` ink, `#b8b3ff` lavender shade, `#ff5fa8` pink accent; `sfx('don'|'shu'|'kachi'|'pon'|'zuza'|'gogo')`.
- **Arabic / Neo-Geometric**: `#fdfbf7` warm parchment, `#14213d` deep indigo ink, `#e0a96d` brass/gold accent, `#2a9d8f` turquoise; 8-point star (`kira` / `burst`) + geometric `shards` + custom traced Arabic onomatopoeia (`طق!` / `بوم!`).
- **Retro Arcade / Pixel**: `#0f1021` dark CRT card, `#00f5d4` cyan ink, `#ff006e` magenta accent, `0px` border radius (`--sk-r: 0`), pixel-grid SVG actor (`claude-code/claude-code.js`), `shards` + `lines`.
- **Pop-Art / Western Comic**: `#fffbe6` cream, `#111` thick ink (`--sk-bw: 4px`), `#ff3b30` / `#ffcc00` accents, `dotted()` SFX.

## 2. Adding Custom Cultural Lettering (`tools/trace.py`)

To add new words (Arabic, Korean, English comic, or icons) to `WORDS`:
1. Render high-contrast black-on-white PNGs in `art/words/`.
2. Trace to SVG paths with `tools/trace.py` (Potrace) into `WORDS` in `core.js`.
3. Run `node tools/build.mjs` to stamp into all standalone component files.

## 3. Mascot & Multi-Story Architecture

- Keep one clean SVG `<g class="actor">` driven by CSS vars (`--jump`, `--tx`, `--tilt`, `--armL`, `--armR`).
- Swap `<g class="headgear">`, `<g class="prop">`, and `<g class="face">` per story (`setStory(name)`), keeping the physics loop identical.
