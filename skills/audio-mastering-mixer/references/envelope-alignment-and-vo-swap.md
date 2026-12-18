# Envelope Alignment and Non-Destructive VO Swaps

Speech recognizers and generative music models do not produce frame-accurate timing marks on their own. Always verify onsets against measured audio energy.

## 1. Measured RMS Envelope Over Raw Whisper Timestamps

Whisper and similar ASR tools give accurate word order, but word timestamps frequently drift `0.3` to `0.6 s` early or late next to pauses.

1. Run ASR (`whisper-cpp` or `faster-whisper`) to establish the word list and approximate window.
2. Compute a `10 ms` or `50 ms` RMS energy envelope and run FFmpeg `silencedetect` (`-30 dB`, `0.1 s` minimum) to locate true acoustic onsets.
3. Store all verified cue timestamps in one shared timing table (such as `T` or `VO` in `lib.js`) so picture, typography, and SFX read from a single source of truth.

## 2. True Silence Before Hero Hits and Foley Experiments

- When a sound effect must be heard clearly on its own, request `[pause]` tags in the voiceover script or stretch the gap in the mix.
- Leave at least `60 ms` of true silence in the music and ambient stems immediately before a hero impact or climax hit.
- Measure generated music cues with an energy envelope before placing them. Generative music often starts with several seconds of silence or places its main accent off-mark. Align the measured accent peak to the hero or logo frame rather than trusting `t = 0`.

## 3. Non-Destructive Voiceover Swaps

When a client delivers a revised voiceover after scenes are already animated:

1. Align the old and new voiceover stems using MFCC Dynamic Time Warping (DTW), hand-pinning anchors on any reworded phrases where DTW drifts.
2. Build a piecewise-linear time-warp table mapping the new audio clock back to the original scene clock.
3. Apply `unwarp(t)` inside `window.seek(t)` and the same warp mapping inside the audio mix script so every existing scene stays intact while hitting the new voiceover cues.
4. Keep all on-screen copy in a single `COPY` table so wording updates never require hunting across scene files.
