---
tags: [hustlexp, design, video, round-log]
---
# Launch video v5 (motion pass, inside round V3)

## Brief (2026-12-02)
- [founder] "we need to keep advancing the caliber of the video to reference material"; approved the measured motion targets: "YES".
- [rule] Locks unchanged: A, C (with its 0.3 s hold), E1, and their transitions. The round V3 form (score, phone realism, typing sound, scene verdicts, 16:9 approval, S1–S5) is still open; its answers fold into the next build.
- Targets, from `05-References/video/Motion-Measurements.md`: moves 0.6–1.2 s, ease-in 0.2–0.3 s, glide to rest 0.35–0.9 s; one move per beat; hard cuts where a whip isn't earning its place.

## What changed
- **A move curve measured against the references**: speed peaks at 23% of the move, then a long glide to rest (cubic-bezier 0.35, 0, 0.1, 1). The camera's keyframes can now carry their own curve; drifts keep the old symmetric curve.
- **One move per beat**: typing scene, in on the typing, across to the AI question, down to the reply, out to the ready request (four moves of 0.75–0.9 s, where v4 made six short reframes). Business: a longer push onto the request, one glide down to $180 → $193.50. Approve: one move straight in to $193.50 (was two), one out to Approve. Done: one glide in on the proof, one across to the code.
- **Transitions A/B**: hard cuts customer → business (9.6 s, on the bar line) and approve → done (18.3 s, on the beat), each with a low hit in place of the whoosh; or v4's whips. The cut variant drops the motion-blur windows at those two points, so no frame blends across a cut. "Ready for quotes." leaves before the first cut; the disclaimer stays on through both cuts.
- Untouched: every camera key in A's segment, from C's lead-in (12.25 s) through C's exit (14.65 s internal), and from 20.55 s internal into E1.

## Checks
- Regression (lockstep pages, `regress3.py`): A identical to v2 at every sample (0%). C identical at every sample with its hold mapped, except the same one frame as v4 (0.17% of pixels, at most 3 levels). A, C's segment boundaries, E1 and F reuse v4's rendered files; only 2.4–11.4 s and 11.4–21.3 s were re-rendered.
- Both cuts checked frame by frame: no blended frame; the disclaimer stays on through both cuts (a one-frame jump of its position at the second cut was found and fixed).
- 28.0 s; −14.2 LUFS; true peak −2.0 to −2.1 dBFS on all four variants (cuts/whips × clicks/silent).

## Measured against the references (same code as `05-References/video/Motion-Measurements.md`)
| Phone scenes (2.4–12.6 s) | v4 | v5 whips | v5 cuts | fomo profile feeds | fomo replay cards |
|---|---|---|---|---|---|
| Median move length | 0.30 s | 0.57 s | 0.50 s | 0.57 s | 1.30 s |
| Median ease-in | 0.07 s | 0.17 s | 0.17 s | 0.17 s | 0.27 s |
| Median settle | 0.17 s | 0.37 s | 0.30 s | 0.33 s | 0.93 s |

- The main camera moves now run 0.6–1.0 s (typing push 0.97 s, to the question 0.8 s, to the reply 0.67 s, pull-back 0.77 s, business push 0.8 s), inside the target. The medians include the slow drifts between moves: where a drift picks up past 3% of the frame per second, the tool counts it as a short move, which pulls the medians down and the count of moves per 10 s up (8.8 → 12).
- v5 now matches profile feeds on move length, ease-in and settle; it is still well short of replay cards' long glides.
- Next motion step, if wanted: make the drifts between moves continuous and slower (≤ 1.5%/s, like the references) so they stop reading as small moves of their own.

## Files
- Builds: `09-Prototypes/launch-video/v5/` (cuts and whips, soft-click sound, 720p) and frames. Source: `11-Source/launch-video/` (film3.js, music3.py, render_film3.py, assemble5.py).
