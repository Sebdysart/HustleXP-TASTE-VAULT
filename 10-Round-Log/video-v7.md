---
tags: [hustlexp, design, video, round-log]
---
# Launch video v7 (round V4 answers → round V5 review)

## Brief (from the V4 form, 2026-12-03; score 8)
- [founder] Phones: "Closer, not there". "the AI generated glimmer/ light reflection on the screen looks sloppy, and can we enhance the overall quality of the UI on the phone".
- [founder] Least premium: "quality of the UI compared to the video I'm about to send you". The reference (uploaded 2026-12-03, 14.6 s, 1080 × 1350, 60 fps) is a light-mode fintech UI motion piece: a flat phone square to camera, big type, bottom sheets that morph between states, rolling pickers, a number pad and calendar, soft grey tap circles.
- [founder] Direction picked: "both, in order": upgrade the real-app footage now; design one hero UI moment for the film next round.
- [founder] Finish Silver. Suggestions accepted: S2 fuller AI question, S3 livelier drift. Declined: S1 reframe typing.
- [rule] Locks: A, C (with its hold), E1, and their frames.

## What changed
- **60 fps**: the five app scenes re-filmed on the virtual clock at 60 frames a second (JPEG quality 97, was 93 at 30 fps), and the whole film rendered at 60 fps (motion-blur windows at 12 sub-frames).
- **No glimmer**: the glass sheen layer is off, and the glints on the phone screens (Send, the ready card, Send quote, Accept, the code) are gone. A1, E1 and the end card keep theirs.
- **Square to camera while reading**: the reading poses now turn the phone 6–7° (was 13–20°), as the reference holds its phone; the moves between them still turn in 3D.
- **Tap circles**: a soft light circle where a finger presses (Send, the reply Send, the business request, Send quote, Review proposal, Accept, Review completion proof), as screen recordings with touches shown do. Positions come from the recordings.
- **S2 fuller AI question**: in the real app the request card sits below the question, above the reply bar; the shot now frames the whole chat (question, request card, reply bar).
- **S3 livelier drift**: holds push in 3.5% a second (was 2%) with 14 px a second of travel.

## Checks
- Regression on the v7 film (lockstep pages): A identical to v2 at every sample; C identical except the same one frame as v4–v6 (0.17%, at most 3 levels). The locked scenes are now rendered at 60 fps; their frames at every shared moment are the same.
- The 60 fps recordings match the 30 fps ones at the same moments (mean difference 0.06–0.5 levels).
- Tap circles checked at each press; a circle that started as a push began now rides the outgoing screen (found in the first render, fixed and re-rendered).
- 34.3 s at 60 fps; −14.2 LUFS; true peak −1.9 dBFS.
- No blind-judge pass this round: the changes (60 fps, tap circles, no glimmer, flatter reads) do not show in 440 px stills.

## Next round (founder's "both, in order")
- Design one hero UI moment for the film in the reference's language (big type, a bottom sheet that morphs, rolling values), built on HustleXP's real flow and copy.

## Files
- Build: `09-Prototypes/launch-video/v7/` (720p60). Source: `11-Source/launch-video/` (film3.js, apprec.py, render_film3.py, assemble7.py).
