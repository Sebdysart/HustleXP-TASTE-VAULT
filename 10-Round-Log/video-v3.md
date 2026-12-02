---
tags: [hustlexp, design, video, round-log]
---
# Launch video v3 (round V1 build → round V2 review)

## Brief (from the V1 form, 2026-12-01; "GO" on What I heard)
- [founder] A **Keep**, but "make the sparkle more 3d immersive around the text looks very 2d AI slop". Interpretive → A/B: **A1** depth field of glints the camera drifts through; **A2** one hero glint that flies in from depth and flares on the full stop.
- [founder] B **Rework**: "the phone looks very 2d and the screen should have that glossy look and Zoom in on the text being typed".
- [founder] C **Keep** (locked). D **Tweak**: "same as B phone is flat UI". E **Tweak** (no note) → A/B: **E1** one promise at a time on one turning 3D tile; **E2** the v2 row with three 3D tiles.
- [founder] F **Tweak**: "show the app store and android store icons". Apps live on iOS and Android when the video posts. Official badges, unmodified.
- [founder] Sound **Tweak**: "the sound of you typing words into the AI intake is super annoying not clean and satisfying at all."
- [founder] Least premium: "the journeys on the phones, WE need to reach reference material. you need to act like a expert launch video designer". Pointer: mattypark/Motion-graphics-skill.
- [founder] Accepted: S2 done beat, S3 business beat, S4 9:16 cut, S5 fewer words, S6 6 s bumper. S4 and S6 follow once the 16:9 cut is approved.
- [rule] Real app UI only, illustrative data; "Businesses and prices are illustrative." on every business or price shot; no names/quotes/ratings on generated people; "HustleXP platform fee", never "payout", in our own copy.

## What was built (v3, 16:9, 1080p30; 27.2 s first cut, 27.7 s after the fix pass)
- **Real 3D phone** (Three.js, rendered per frame): extruded titanium body, black front glass, self-lit screen under a clearcoat that picks up a dark studio of softboxes, a moving glass sheen, side buttons. The screen is the real app filmed at 4× on a virtual clock (`hustlexp-mobile` web export, local fixtures).
- **Camera, not a flat card**: the phone is moved in true perspective. B pushes in on the text box while the job is typed (about 2.5×), pulls back for the AI question, pushes in on the reply, then the **ready card lifts off the glass** as a 3D card with its own shadow. D: the **quote card lifts off** the request screen, then the proposal and Accept. Done beat: the **proof photo lifts off**.
- **Business beat (S3, new, 9.6–12.6 s)**: the HustleXP Business app (business variant of the same repo): home with 1 request waiting → camera swing → $180 typed in the quote form, fee estimate, Send quote. Caption "HustleXP Business / Request in. / Quote out."
- **Done beat (S2, new, 17.6–21.4 s after the fix pass)**: customer task page → Review completion proof → proof photo → completion code. Caption "Proof, then done."
- **Captions (S5)**: Describe it. · Answer a question. · Ready for quotes. · Request in. Quote out. · Approve it. · Proof, then done. (all **proposed** in the copy deck).
- **A and C**: same code, timing and styles as v2 (C 3.0 s later). Only A's sparkle changed.
- **E**: 3D icon tiles built from the site's own trust icon drawings (no icon library).
- **F**: v2 end card + a store badge row. **Placeholders** until the official App Store and Google Play badge files are in (download needs Sebastian's OK, or he drops the files).
- **Sound**: typing is now a few soft, rounded taps (low-mid body, darkened transient) on chosen keystrokes, not a tick per letter; effects only on changes (send, question, ready, card lifts, request ding, quote sent, accept, completion code). Two-pass loudnorm to −14 LUFS, −1.5 dBTP.
- Kept out of frame on purpose: the business app's sent-quote screen labels the business amount "Your payout"; the beat cuts on Send quote. The customer greeting shows the demo account name ("Hello, Riley"), as in v2.

## Critique and blind judge (pass 1, on the first v3 cut)
- **Blind judge** (45 frames, 440 px, random IDs; fomo frames are evenly sampled, ours are key moments, so compare gaps with care): v3 mean **5.5**, v2 mean **5.5**, fomo frames mean **5.0** (their best frames **7**; nothing in the pool reached 8). v3 best 6; the end card scored 3 because of the badge placeholders. Common weaknesses named: flat lighting (dark phone on dark canvas) and no single readable point on dense screens; "cheap sparkles and bokeh" on the open.
- **Critic** (frame-by-frame at 10–30 fps, OCR, ebur128). Top issues: no isolated hero object (card lifts barely left the glass); phone still flat (no rim, black-on-black in dark scenes); the AI question was never readable and typing ran at 46–80 characters a second; stepped blur on whips; sparkles read as stickers and were reused five times in the app; E1 holds too short; violet missing for the last third; typing taps inaudible on phone speakers; disclaimer too small at phone size. Picks: **A1** over A2, **E1** over E2 if retimed.

## Fix pass (what critic and judge agree on, filtered through the Keep Register)
- Card lifts leave the phone: about 30 mm forward, 13–24 mm past the edge toward open frame, 1.22×, turned 12° to the camera, with a shadow.
- Payoff close-ups held about a second: the typed job, **the AI's question** (2.9×), the reply, $180 → $193.50 (business), $193.50 (customer), the completion code.
- Typing at a readable 25 characters a second, with a shorter illustrative job ("Clean the gutters on my 2-story house.") and reply ("About 140 feet."); the AI's question now reads "About how long are the gutters?".
- Phone: polished chamfer and crisper studio strips for an edge line; true app colors on the glass (no tone mapping on the screen); a lavender edge light on the dark scenes; the sheen travels with each camera move. The 3D layer now draws above outgoing captions, as the v2 phone did.
- Sparkles: A1 rebuilt (six glints within ~1.5 cap heights and kept off the letters, three soft glints crossing near the lens, a light sweep across "handled."); in the app, one glint per moment instead of clusters.
- E on the violet field (dark glass tiles); E1 holds 0.7 / 0.6 / 0.55 s with 0.2 s turns; chimes on each title.
- Sound: typing is a soft high-mid click texture on the 100 BPM sixteenths, about 6 dB under the music, only while typing; each Send is a pitched pop and a short chime.
- Disclaimer 27 px at 92% white (was 21 px at 78%).
- Whip blur 24 samples (was 16).
- Not applied, for Sebastian (touch locks or his decisions): scene C's line holds about 0.4 s (locked); app copy says "HustleXP customer fee" (the app's own wording, shown as-is); glow/bokeh beyond "sparkles and light sweeps"; overall length 27.7 s vs 18–22 s references (the 6 s bumper, S6, is the short cut); making badges the end card's primary action.

## After the fix pass (27.7 s cut)
- **Blind judge, pass 2** (46 frames, new random IDs): v3 mean **5.9** (pass 1: 5.5); **6.2 without the end card**, which still scores 3 for the badge placeholders. v3 top quartile **7.0** vs the fomo frames' top quartile **7.2** (gap about −0.2; scores swing about ±0.5 between runs). v2 mean 5.3. The four 7s are the lifted cards (ready card, quote card, proof photo) and the business fee close-up. Weakest v3 frame: the AI-question close-up (5, "mostly empty screen with one line"). Best reference frame scored 8 (tight close-up with depth of field).
- **Regression guard**: A and C render pixel-identical to v2 at every sample (both A variants; C at +3.0 s), except one entrance frame of C (0.17 % of pixels, at most 3 levels: floating-point rounding of the shifted time). Encoded A frames match v2 within encoding noise.
- **Sound**: −14.1 LUFS integrated, −1.8 dBTP true peak.

## Files
- Builds: `09-Prototypes/launch-video/v3/` (preview copies of the four A/E combinations, strip frames).
- Source: `11-Source/launch-video/` (film3.html/js, phone3d.js, apprec.py with bizhome/bizquote/done scenes, fixtures_biz.py, fixtures_done.py, render_film3.py, music3.py, assemble3.py).
