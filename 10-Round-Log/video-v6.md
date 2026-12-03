---
tags: [hustlexp, design, video, round-log]
---
# Launch video v6 (round V3 answers → round V4 review)

## Brief (from the V3 form, 2026-12-02; score 8)
- [founder] Phones: "No". Note: "just looks like a ai generated object not a real phone could you find a google image of a real iphone apple image and use it as a reference . like you could code the image best you can then use it?"
- [founder] Least premium: "the speed is too fast and not quite at reference caliber".
- [founder] Typing sound: silent, with only the Send. Suggestions accepted: S1 smoother drifts, S2 whole keyboard, S3 tighter AI question, S4 iOS push transitions. Declined: S5, S6. Every scene rated Tweak.
- [rule] Locks: A, C (with its 0.3 s hold), E1, and their frames. Transitions were not picked; the hard-cut version is the one Sebastian asked to download and share, so v6 keeps hard cuts.

## What changed
- **The iPhone, rebuilt against Apple's reference.** Apple's iPhone 18 Pro product images and tech specs (apple.com, viewed in the built-in browser; nothing downloaded) were compared side by side with renders of our phone at the same angle. The old phone failed in four ways: a band that read as a black outline, no visible metal rim around the face, a black border about half the real width, and screen blacks lifted to grey by reflections. The rebuild:
  - Apple's published size: 71.9 × 150.0 × 8.75 mm; display 66.7 mm wide (1206 px at 460 ppi), about 2 mm of black border;
  - a satin (bead-blasted) aluminum band with contoured front and back edges (1.6 mm), so it catches broad soft gradients;
  - a 2.5D glass edge sitting just proud of the band; raised pill buttons in the band's metal; a nearly flush sapphire Camera Control; antenna breaks;
  - its own soft studio light (large sources, a gradient dome), separate from the stage light the locked scenes use;
  - an unlit display, so app blacks stay black; a faint glass sheen above it.
  - Finish: Silver (reads as metal on violet and dark). Black, Glacier and Burgundy are one switch away.
- **Slower.** A film clock (`warp.json`) plays the phone scenes slower: intake 7.2 → 9.6 s (4 bars), business 3.0 → 4.8 s (2 bars), approve 4.6 s (8 beats to the cut), done 3.8 s. A, C (with its hold), E1 and F run at 1x. 28.0 → 34.3 s. The music keeps 100 BPM; its sections follow the picture.
- **S1 smoother drifts**: between moves the pose holds and a slow continuous push and turn keeps the camera alive (fading out before C's lead-in and before E1).
- **S2 whole keyboard**: the typing shots frame the text and the whole keyboard (zoom about 1.8; the price shot about 2.15 with the whole number pad).
- **S3 tight AI question**: zoom 3.3, the question across the right half of the frame.
- **S4 iOS push transitions**: home → chat (intake), business home → quote screen (replacing the swing), request → proposal (approve), task → completion proof (done). The new screen slides in from the right over the old one, which moves a third of the way left and dims; the status bar stays put.
- Hard cuts kept; typing clicks off.

## Files
- Builds: `09-Prototypes/launch-video/v6/`. Source: `11-Source/launch-video/` (phone3d.js, film3.js, warp.json, warp.py, music3.py, render_film3.py, assemble6.py, phonetest.html, ptshot.py, regress3.py).

## Checks
- Regression on the v6 clock (lockstep pages, `regress3.py`): A identical to v2 at every sample (0%); C identical at every sample with its hold mapped, except the same one frame as v4 and v5 (0.17% of pixels, at most 3 levels). E1 and the end card compared with v5 at six moments: identical (0%).
- Phone check: renders of the rebuilt phone at Apple's product-shot angle on a light background, side by side with the reference (`phonetest.html`, `ptshot.py`). Screen blacks measure (9, 8, 13) against the app's (7, 6, 11); the old phone's screen lifted them to about (37, 36, 42).
- 34.3 s; −14.2 LUFS; true peak −1.9 dBFS.

## Motion against the references (same tool as `05-References/video/Motion-Measurements.md`)
| Phone scenes | v5 | v6 | fomo profile feeds | fomo replay cards |
|---|---|---|---|---|
| Moves per 10 s | 12.7 | 7.6 | 11.4 | 5.0 |
| Median move length | 0.50 s | 0.80 s | 0.57 s | 1.30 s |
| Median ease-in | 0.17 s | 0.23 s | 0.17 s | 0.27 s |
| Median settle | 0.30 s | 0.50 s | 0.33 s | 0.93 s |
| Median hold | 0.47 s | 0.77 s | 0.37 s | 1.03 s |

- The main moves (8 of them) run a median 0.93 s with a 0.63 s settle: now between the two reference films, closer to replay cards.
- Still open: the camera measures as standing still in 14% of phone-scene frames (21% in the intake), against 1–2% in the references. The 2%-a-second push during holds is near the tool's resolution; a slightly faster drift with a little travel is the next lever if the founder still feels it.

## Blind judge (2026-12-03, 53 frames at 440 × 248, random IDs; key `10-Round-Log/video-v6-judge-key.json`)
| Cut | Mean | Top quartile |
|---|---|---|
| fomo references (27 frames) | 5.33 | 7.00 |
| v5 | 6.00 | 7.00 |
| **v6** | **5.85** | 7.00 |

- Within the judge's ±0.5 noise of v5. The judge sees small stills, so the phone body and the pacing are not what it scores.
- Lost points on v6: the typing frame (5, was 7): "The keyboard takes over the frame and pushes the actual request text to the top edge". The AI question (5): "the screen is still mostly empty". Proposed fix: frame the typing shots so the text sits a third of the way down with the keyboard below, and frame the question with the user's request card above it.
- No frame from any film scored 8; the top score was 7.
