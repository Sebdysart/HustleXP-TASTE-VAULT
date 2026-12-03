---
tags: [hustlexp, design, video, references, motion]
---
# Motion measurements: fomo references vs our launch video

Measured 2026-12-02, at Sebastian's request, to move the phone shots toward reference caliber. Every frame pair of both fomo films (played in the built-in browser, 1920×1080, 30 fps; nothing downloaded) and of v4 was measured with the same code: block-matched motion on a 320×180 grayscale copy, fitted to pan, zoom and rotation, with a 5-frame median against tracker glitches. Code: `11-Source/launch-video/motion/` (mm.js measures, analyze.js summarises). Data: `motion-data/`.

Checked on synthetic moves first: clean pans and zooms read within about 5%. Peak speeds inside motion-blurred whips are not reliable and are left out below.

## Results
"Move" = the picture travels or zooms faster than 3% of the frame width (or 3% scale) per second. "Hold" = slower than that, including the slow drift.

| | fomo replay cards | fomo profile feeds | **v4** | v4 phone scenes (B, business) |
|---|---|---|---|---|
| Hard cuts | 5 in 22 s | 8 in 18.5 s | 2 in 28 s | 0 |
| Moves per 10 s | 5.0 | 11.4 | 8.2 | 8.8 |
| Median move length | **1.30 s** | **0.57 s** | 0.33 s | 0.30 s |
| Median ease-in (start to peak) | 0.27 s | 0.17 s | 0.10 s | 0.07 s |
| Median settle (peak to rest) | **0.93 s** | **0.33 s** | 0.17 s | 0.17 s |
| Median hold between moves | 1.03 s | 0.37 s | 0.53 s | 0.60 s |
| Fully still | 1% | 2% | 5% | 0% |
| Slow push during holds | 1.6%/s | 1.2%/s | 1.1%/s | — |

## What it says
- **Our moves are too short and stop too hard.** The references' moves last 2–4× longer, and they settle 2–5× more slowly: a long ease-out tail, so the camera glides to rest instead of parking. Ours accelerate in 0.1 s and stop in 0.17 s, which reads as small, mechanical reframes.
- **Same density, different shape.** Profile feeds moves as often as we do; replay cards moves half as often. Neither makes our many quick nudges: they make fewer, longer moves per idea.
- **They cut; we chain.** The references hard-cut between ideas every 2–4 s. v4 joins almost everything with whips and continuous moves.
- **Matched already:** the slow push while holding (1.1–1.6%/s), never fully still, and how much changes in-screen while the camera holds (typing, numbers).

## Targets for the next build (proposed, not yet approved)
- Phone moves: about 0.6–1.2 s each, ease-in 0.2–0.3 s, ease-out settle 0.35–0.9 s (an expo-out tail).
- One move per beat in B and business, where v4 makes two or three.
- Hard cuts between beats where a whip isn't doing work. Touching A, C and E1 transitions needs Sebastian's unlock.

Related: [[Video References]] · [[Keep Register]] · `10-Round-Log/video-v4.md`
