# Arabic Kinetic Typography and Production Craft

Arabic motion graphics require strict glyph, shaping, layout, and narrative discipline that differs from Latin type workflows.

## 1. Arabic Shaping and Diacritic Rules

- **Never split Arabic words into per-letter spans**: even with Zero-Width Joiners (`ZWJ`), per-letter `<span>` elements break ligatures and letter connections (such as `ال` and `الت`). Animate whole words, horizontal/vertical slices, `clip-path` wipes, or `tatweel` stretches instead.
- **No shadda or diacritics on screen**: never write shadda (`ّ`) or tashkeel in on-screen Arabic text. Keep diacritics strictly in the voiceover script for pronunciation, and render clean unvocalized forms on screen.
- **Specimen every display font before locking**: render a test card containing the exact script words (including final `ي`, `ك`, `د`, and digits `0` to `9`) at final sizes before choosing a typeface. Some display fonts drop dots on final `ي`, break `د + ّ`, or render Latin `0` like Arabic `٥`.
- **Two-font hierarchy**: pair one expressive display face for hero words with one clean geometric sans for pills, labels, and small numerals. Use Western digits (`0-9`) consistently unless the brand explicitly mandates Eastern Arabic numerals.

## 2. Layout, Copy, and Contrast Discipline

- **Single `COPY` table**: store all on-screen strings in one `COPY` dictionary and load fonts from it. Strip guillemets (`«»`) from literal strings so quote marks never leak onto screen. Design hero lines with `40%` horizontal growth headroom for late copy swaps.
- **One word, one place per screen**: never repeat the same keyword in both a floating tag and the headline simultaneously. Lists should display only past items while the headline carries the active beat.
- **Double-offset guard**: when using a centered transform helper (`cx: true` translating `-50%, -50%`), set the element's CSS `left: 0; top: 0` so coordinates are not applied twice.
- **Contrast over photography**: verify body and small text contrast is at least `4.5:1`. Over mid-tone or busy photos, darken behind text with a directional gradient scrim or place markers on solid areas.

## 3. Narrative Unity and Match Cuts

- **One governing idea**: every scene must derive from a single visual metaphor tied to the brand or message (such as a viewfinder, an opening eyelid, or a harbour). Reject decorative styles that lack a unifying thesis.
- **Coordinate-locked match cuts**: define transitions by shared screen coordinates (for example, shrinking a `33 px` crest dot at `(540, 625)` into a `7 px` blueprint ball dot) rather than arbitrary crossfades.
- **Physics-first briefs**: specify spring stiffness, gravity, anticipation, impact squash, and shrink-to-exit thresholds in the brief. Never repeat the same kinetic move back to back across consecutive beats.
- **Never copy references frame-for-frame**: extract the structural grammar (camera rhythm, pacing, contrast) and rebuild it in the client's own visual world and real assets.
