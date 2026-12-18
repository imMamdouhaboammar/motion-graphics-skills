# Starter Kit Prompts and Style Presets

Eleven tested, copy-ready prompts for building code-driven motion graphics with HyperFrames. Pair any production prompt (08 to 11) with one of the four style blocks (04 to 07).

## PROMPT 01 · Environment Setup

Run once in a new workspace to verify Node.js 22+, FFmpeg, `whisper-cpp`, and HyperFrames skills:

```text
Set up this computer so I can make videos with HyperFrames. First work out if I am on a Mac or on Windows, then:

1. Check I have Node.js 22 or newer. If not, install it (Homebrew on Mac, winget on Windows).
2. Check I have FFmpeg. If not, install it the same way.
3. Check I have whisper-cpp, which turns speech into timed text. If not, install it (Homebrew on Mac, or latest release from github.com/ggml-org/whisper.cpp on Windows added to PATH).
4. Install the HyperFrames skills with npx hyperframes skills.
5. Run npx hyperframes doctor and read the result.

Ignore optional tools (Docker, Kokoro, MusicGen). If something needs admin rights, stop and give me the exact command.
```

## PROMPT 02 · First Render (6s Verification)

```text
Make me a 6-second video with HyperFrames in this folder, 1920x1080 at 30 fps.

One white frosted-glass card in the middle of a soft purple-to-blue gradient background. On the card: a small grey label that says MY FIRST RENDER, a big number that counts up from 0 to 100, and a green pill that says Made with Code.

The card rises in at the start. The number counts up over 2 seconds. The green pill pops in at 4 seconds.

Use the Inter font. Render it to renders/first.mp4 and tell me where the file is.
```

## PROMPT 03 · The 10 Canonical Moves Demo (14s)

```text
Make a 14-second demo video with HyperFrames in this folder, 1080x1920 at 30 fps, that shows 10 animation moves one after another, about 1.3 seconds each. Each move animates a simple white card on a dark background, with the name of the move written small above it:

1. Rise: the card fades in while moving up 40px.
2. Pop: the card scales from 0.6 to 1 with a little overshoot.
3. Count-up: a number rolls from 0 to 500.
4. Checklist tick: three lines get a green tick, one after the other.
5. Typewriter: a sentence types itself letter by letter.
6. Slide-in: the card slides in from the right.
7. Blur-in: the card goes from blurry to sharp.
8. Punch-in: the whole frame zooms in 15% fast, then holds.
9. Reframe: a full-screen panel shrinks into a rounded card in the bottom half while a new card appears on top.
10. Bar fill: a progress bar fills from 0 to 100%.

Render to renders/moves.mp4.
```

## PROMPT 04 · Style · Kinetic Type

Append under PROMPT 08, 09, 10, or 11:

```text
STYLE: Kinetic Type
- The text is the whole video. No cards, no boxes.
- Font: Archivo Black, all caps, huge. The main word fills most of the width.
- Colours: black background, white text, one accent colour #c6ff3d for the most important word on each screen.
- Motion: words slam in one by one, fast and snappy (power4.out, 0.25 to 0.4 seconds). Mix the moves: slide in from the side, stretch from squashed to full height, split the letters apart and back together. Each screen exits fast before the next one hits.
- Cut the screens on the rhythm of the words, like a beat.
```

## PROMPT 05 · Style · Liquid Glass

Append under PROMPT 08, 09, 10, or 11:

```text
STYLE: Liquid Glass
- Frosted glass cards: white at about 80% opacity, 30px background blur, thin white border, big rounded corners (32px), soft shadow.
- Background: soft light gradient with two or three blurred colour blobs (pale blue, lilac, peach) drifting slowly.
- Font: Inter (700 for headings, 400 for small text). Dark grey text #1d1d1f, small uppercase grey labels above headings.
- Accent: green #34c759, only for ticks and checks.
- Motion: calm and smooth. Cards rise 30px and fade in with power3.out over 0.6 seconds, scaling up slightly from 0.96. Text arrives piece by piece. Nothing bounces.
```

## PROMPT 06 · Style · Editorial Grain

Append under PROMPT 08, 09, 10, or 11:

```text
STYLE: Editorial Grain
- It should look like a printed magazine page, not a screen.
- Background: warm paper colour #efe8dc with visible film grain over everything (an animated SVG noise layer at about 12% opacity).
- Font: Instrument Serif (upright and italic) for headlines, large. Small labels in Inter 400, uppercase, letter-spaced.
- Colours: ink black #1a1a1a and one deep red accent #c2412d.
- Shapes: cut-out paper rectangles behind key words, slightly rotated (1 to 3 degrees), thin rules, and small page numbers in the corners.
- Motion: unhurried and a bit imperfect. Staggered timings that are not perfectly even, gentle slides and wipes, no bounces.
```

## PROMPT 07 · Style · Pop Bold

Append under PROMPT 08, 09, 10, or 11:

```text
STYLE: Pop Bold
- Loud, playful, flat colour. No gradients, no glass.
- Font: Bricolage Grotesque ExtraBold, big and chunky.
- Colours: flat blocks of #c6ff3d (lime), #8a3cff (purple), #ff4fd8 (pink) and #111111, with 4px black outlines and hard 8px offset shadows with no blur.
- Extras: rotating star and circle stickers, little arrows, a few simple shapes drawn in CSS.
- Motion: bouncy and springy. Things pop in with back.out(2.5), overshoot, wobble a little, squash and stretch. Stickers spin slowly the whole time.
```

## PROMPT 08 · Text-Only Vertical Video (15s)

```text
Make a 15-second vertical video (1080x1920, 30 fps) with HyperFrames in this folder, made only of animated text. No footage.

Script:
- 0 to 3s: [HOOK LINE]
- 3 to 7s: [PROBLEM LINE]
- 7 to 12s: [SOLUTION LINE]
- 12 to 15s: [CTA LINE]

Keep all text inside the 9:16 safe zone (top 170px, bottom 384px, right 162px clear). Render to renders/text-only.mp4.
```

## PROMPT 09 · Product UI Walkthrough (20s)

```text
Make a 20-second product demo (1920x1080, 30 fps) with HyperFrames using screenshots in assets/.

Show an opening title card, then three feature beats with a smooth camera push-in and a subtle cursor highlight on the active control, ending on a clean brand lockup. Render to renders/product-demo.mp4.
```

## PROMPT 10 · Data and Milestone Reel (15s)

```text
Make a 15-second vertical reel (1080x1920, 30 fps) with HyperFrames showing three key metrics counting up sequentially, followed by a checklist of three shipped milestones and a closing CTA. Render to renders/milestone-reel.mp4.
```

## PROMPT 11 · Audio-Synced Brand Film with Foley

```text
Make a vertical brand film (1080x1920, 30 fps) locked to the voiceover in audio/vo.wav and the SFX stems in sfx/.

1. Transcribe audio/vo.wav and verify word onsets against the measured RMS envelope.
2. Time every headline entrance to its spoken cue.
3. Add subtle tactile SFX (tick, pop, chime) on visual beats, leaving 60ms of silence before the hero hit.
4. Normalize the final mix to -14 LUFS and -1.25 dBTP. Render to renders/brand-film.mp4.
```
