---
tags: [hustlexp, design, video, round-log]
---
# Launch video v4 (round V2 build → round V3 review)

## Brief (from the V2 form, 2026-12-02; score 8)
- [founder] Least premium: "the iPhones dont look realistic, it should feel like actual IOS simulator". B, business and done rated Tweak with no note: the phone note applies to every phone scene (D too).
- [founder] E1 (one at a time) chosen; C may hold 0.3 s longer; soft glows and bokeh allowed in video; the app's fee wording shown as-is; official store badges, downloaded with his OK; S5 typing-sound A/B accepted, S1–S4 declined.
- [rule] Locks: A (except the sparkle), C (except its +0.3 s hold), E1.
- Not possible: literal iOS Simulator footage (no Xcode on Sebastian's Mac). Offered as an option if he installs Xcode.

## What changed
- **The iPhone itself**: iPhone Pro proportions (71.5 × 150.6 mm, display kept at the app's 393 × 852), continuous-curve corners on the body and the display (superellipse, not circular arcs), a flat titanium band with small rounded edges (no pill edge), a thin polished edge where glass meets band, antenna breaks, the real button set (Action, volume up and down, side button, Camera Control), an even 1.2–1.6 mm bezel, a quieter glass reflection.
- **iOS's own chrome**: the iOS status bar (9:41, cellular, Wi-Fi, battery, set in Inter as the stand-in for SF Pro), Dynamic Island at its real size and place, the home indicator.
- **The iOS keyboard (dark)** whenever someone types: it slides up with iOS's curve, the predictive bar suggests the word being typed, each key pops up as it is pressed, the 123 layout comes up for "2-story", "140" and the full stops, and Shift is on for the first capital. The business price uses the iOS number pad, which drops away before the fee estimate.
- **The chat's input bar rides up on the keyboard**, as it does on iOS; the camera follows it.
- **A soft violet backlight** behind the phone on the dark scenes (allowed now), so the silhouette holds.
- **Scene C** holds its line 0.3 s longer (the film's clock pauses for 0.3 s at 13.5 s); everything after moves 0.3 s later. 28.0 s total.
- **End card**: the official App Store and Google Play badges at the same visible height, faded in only.
- **Sound A/B (S5)**: soft clicks on the beat while typing, or silence with only the Send.

## Files
- Builds: `09-Prototypes/launch-video/v4/`. Source: `11-Source/launch-video/` (phone3d.js, ioskb.js, film3.js, music3.py, assemble3.py).
- Judge pool: `11-Source/launch-video/judgepool4.py`; key `10-Round-Log/video-v4-judge-key.json`.

## Checks
- Regression (lockstep pages, `regress3.py`): A identical to v2 at 0.2, 0.5, 0.8 and 1.0 s (0%). C identical at every sample with the +0.3 s hold mapped, except one frame (9.9 s in v2 time: 0.17% of pixels, at most 3 levels, a cold-start raster difference seen in v3 too).
- 28.0 s; −14.1 LUFS; true peak −1.6 dBFS (clicks) and −1.8 dBFS (silent).
- Frame check fix (before publish): the keyboard was 3% see-through, so the app's small print could be read through the predictive bar while typing "140". It is now opaque, as iOS's blurred keyboard reads. A repeated "14" in the predictive bar was replaced. Segments 2.4–11.4 s re-rendered.

## Blind judge (2026-12-02, 53 frames, 440 × 248, random IDs)
| Cut | Mean | Without end card | Top quartile |
|---|---|---|---|
| fomo references (27 frames) | 5.33 | — | 7.17 |
| v3 | 6.00 | 6.25 | 7.00 |
| **v4** | **6.15** | 6.17 | 7.00 |

- The end card went from 3 (placeholder badges) to 6 with the official badges.
- Every other scene scored within one point of v3. The judge sees stills at 440 px, so it cannot see the keyboard animation or the iPhone's edge detail; the founder's eye is the measure for realism.
- Judge notes worth acting on: B at 4.0 s, "a keyboard stub cut off at the bottom edge, which adds clutter" (5); B at 5.4 s, the AI question on a mostly empty black screen (5). Both go to the founder as suggestions because they pull against his V1 note to zoom in on the typing.
