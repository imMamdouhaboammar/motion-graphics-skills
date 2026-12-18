# Four Steps films: lessons from Episode 3 (IKEA effect, 85.8 s, six bites)

Read before starting any new Four Steps video. Each lesson says what happened, why, and what to do.

## What worked (keep doing)
1. **Bites with approval gates.** Six bites of 10 to 20 s, each shown and approved before the next. Every correction stayed local and cost minutes, never a rebuild. Hold the join frame (last frame of a bite equals first frame of the next) and re-check it at full size.
2. **One deterministic `seek(t)` page.** Sub-frame averaging (n=4 drafts, n=32 finals), timing only from unique names in `T` (lib.js). Audio cues parse the same `T`, so a retimed word moves picture, type and sound together.
3. **Picture first, then codex, then look again.** Brief codex with a full contract (function names, return shape, timing names, physics constants), let it write the module and its test, then review the frames yourself.
4. **Physics as a brief, not decoration.** Springs, contact, grip, gravity and foot plant stated in the prompt gave motion that reads as real (the child's jump, the magnet snaps, the hand taps).
5. **A different kinetic type move per key line**, chosen by what the word means. Never repeat a treatment.
6. **Sound by measurement.** Hits come from `tools/hits*.js` (real contact times), music is aligned by its measured accent, ducking and a 60 ms silence before the hero hit. Result: -14.1 LUFS, true peak -1.5 dBTP.
7. **Dense contact sheets** (`wip/sheet.sh`, 60 to 90 frames per sheet) found more bugs than any test.

## What failed, and the root cause
| Failure | Root cause | Rule |
|---|---|---|
| Hand covered the visitor's face (bite 5, caught in review of bite 6) | Target set while checking only the hand pose, never the face | Check every prop against faces and the hero object, at full size |
| Kite crossed the visitor's body on its way to his hands | Straight lerp between two positions | Moving props travel on a path that avoids bodies: over the head, then drop |
| Scattered magnet letters spelled USPS, a real brand | Random scatter never checked as a word | After any scatter or shuffle of letters, read the result and test for words and brands |
| Sleeve hid the subject at the taps | Arm built wide, test only checked contact | Arms and sleeves must stay narrower than the palm and out of the subject's silhouette |
| Spirit level capsule overlapped line 1, thought dots read as Arabic letter dots | Decorations placed without measuring ink bounds | No ornament inside the type zone unless measured; dots above Arabic always read as diacritics |
| White card behind peeling words flashed for two frames | Helper layer left visible | Remove helper layers that flash, do not tune them |
| Blue text on a coloured wall (contrast) | Background decided in the 3D scene, text decided separately | Make the area behind type pale in the scene itself (fog the far end of the mat) and run a contrast check |
| «سوّاه» had no reading time | Outro placed on the original VO timing | Move the outro later, not the word shorter |
| Generated music ignored "chord at second 6" | The model does not follow second marks | Measure the envelope, find the real accent, align it. Ask for a bed and a sting as separate files |
| Back of the child's head was a black ball | Camera behind a character built for the front | Design the pose the camera sees: profile, then turn to us |
| Upload to the chat failed 3 times | 19 MB file through the project channel | Always give the exact Mac path as well, and keep a lighter copy |

## Codex: what it is good and bad at
- Good: long self-contained modules with tests (hand IK, crowd walk cycle with foot plants, magnet logo built from the official contour with 0.014 mm error, type layout). All five finished with passing tests.
- Bad: it cannot render WebGL in its sandbox, so every "visual unverified" line in its report is a to-do for you. Passing tests mean the maths is right, not that the picture is right. Every bug above passed codex's tests.
- It overwrites its own files while running. Do not edit them until the thread ends. Keep a copy of the codex version (`wip/*_codex.js`) before your fixes.
- Review order that worked: tests, then frames at full size, then dense sheets, then the moving draft.

## Process rules for the next film
1. Make the storyboard map every beat to a VO timestamp and name the T key.
2. Put the type zone (x 90..990, y 130..420) and safe margins in the first render, not the last.
3. Do a moving draft at n=4 before any n=32 render. Finals are three parallel chunks (about 3 min each), so a wrong final costs 6 minutes. The draft costs 2.
4. After the last scene tweak, re-render every chunk that includes a fix made later (bite 5 needed h2 and h3 again).
5. Compare the first N seconds of the new master with the approved master (ssim); only the changed chunks should differ.
6. Deliver master, preview under 20 MB and a lighter copy under 12 MB, with exact paths, and end with 2 to 3 specific review points.

## On-screen Arabic text (all projects, rule from دوحة 18 Dec)
Never write shadda ( ّ ) or any other diacritic in on-screen text, in every project. Script tags like «تصدّي» or «شِناص» are for the voice only; on screen write «تصدي», «شناص».
