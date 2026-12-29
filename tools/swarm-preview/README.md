# Swarm Preview V2

A local, read-only motion-production replay. It uses the existing rendered film, real scene boundaries, actual source excerpts, frame thumbnails extracted from the render, and a real audio waveform. Collaborator cursors and the easing illustration are explicitly choreographed, not real AI execution or editing telemetry.

## HyperFrames / Motion Graphics Skills

After rendering the project's existing composition (do not re-render solely for the preview):

```sh
python3 tools/swarm-preview/prepare.py \
  --source projects/MY-PROJECT/index.html \
  --video projects/MY-PROJECT/renders/master.mp4 \
  --out projects/MY-PROJECT/swarm-replay
```

Requires Python 3, ffmpeg and ffprobe. No npm install, network or API key. Open the generated `Swarm-Preview.html` in Chrome; keep `render.mp4` beside it. Space toggles play/pause, arrows seek one second, scene thumbnails jump to exact scene times, and the timeline scrubs the actual render. Choose 4, 8, 16 or 32 simulated cursors. Capture view (H) removes optional controls; fullscreen and Mac Shift+Command+5 record the screen. No need to modify the original video.

The adapter reads the main `data-composition-id` duration and explicit `.scene` clips on the lowest applicable track, then reads other data-start/data-duration clips as visual or audio tracks. It never evaluates the HTML or executes the original project. A mismatch between render and source duration fails rather than inventing alignment. For layouts without explicit nonoverlapping scenes, prepare a manifest instead:

```json
{
  "name": "My composition",
  "duration": 12,
  "scenes": [
    {"name": "Opening", "start": 0, "end": 4},
    {"name": "Reveal", "start": 4, "end": 12}
  ],
  "clips": [
    {"name": "Title", "start": 0.2, "end": 3, "track": 2, "kind": "visual"}
  ]
}
```

Use `--manifest timings.json` instead of `--source`. Optional `source` array contains source lines; optional scene `line` is 1-based. Width, height, frame rate, waveform and thumbnails are taken from the actual media. Use only `--video` for a video-only one-scene preview. A source-less replay displays render metadata, not fabricated source. The output can contain the project's original source and video, so share only with intended recipients.

## Verification

```sh
node --test tools/swarm-preview/test.cjs
(cd tools/swarm-preview && python3 -m unittest test_prepare.py)
```

The original synthetic demo can be generated with Pillow + ffmpeg using `python3 demo.py`, followed by `python3 prepare.py --source demo-source.html --video demo.mp4 --out demo-replay`. Run `python3 browser-test.py` with Python Playwright and a Chromium executable set via CHROMIUM_EXECUTABLE. The browser test exercises actual video seek/play, scene list, track strip, source selection, waveform, 32 cursors, capture view and responsive viewport. The optional `record-demo.py` creates a silent screen-capture sample of the replay.

Known boundary: no live agents, no actual file edits, no native video-editor functionality, no automatic MP4 export from the app. Actual project's final video must already exist. The demo soundtrack consists of original short noise-burst edit clicks, not music.
