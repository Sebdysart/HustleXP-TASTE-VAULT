---
title: Round Pay-1 — Lift to pay
date: 2026-12-08
tags: [hustlexp, design, video]
status: active
---
# Round Pay-1 — Lift to pay (UI + showcase video)

**Scope [founder]:** "I want you just to tailor it strictly for UI generation? with a video just showcasing that generation soly". Blueprint: the "Lift to pay — HustleXP blueprint" doc (https://claude.ai/artifact/YBZZ5ZQ6gW4HKTEfP9Se7U). Reference: Charles Postiaux, "Lift to pay" (x.com/PostiauxCharles/status/2128443326667878645), viewed, not downloaded.

## Build
- UI: `11-Source/launch-video/pay/lift.html`, one screen in HustleXP tokens driven by `renderAt(t)`.
- Video: `09-Prototypes/launch-video/pay-1/hustlexp-lift-to-pay-preview.mp4`, 1080 × 1080, 60 fps, 11.0 s, −16.2 LUFS, true peak −2.3 dBFS. Frames: `frames.png`.
- Beats (s): finger lands 1.40 · lift 1.55–3.15 (160 pt, arms at 70% at 2.29) · release 3.55 · fold 0.32 s · paying · check 4.95 · receipt 5.20 · Done tap 8.35 · end card 8.55–11.0.

## Rules applied [rule]
- Aurora glow → flat violet fill (#7C3AED) that grows with the finger; no glows, gradients or screen glimmer.
- UI steps 120/200/320 ms on `cubic-bezier(0.2, 0, 0, 1)`; camera on the approved fomo curve.
- "Design preview" and "Businesses and prices are illustrative." on screen; no card or brand logos; total fixed.

## Not done
- Reference timings not measured; pacing set by eye.
- No blind judge pass this round. Sound unheard by Claude: Sebastian's ear is the check.

## Self-critique (for the form)
- The flat fill reads plainer than the reference's aurora; a richer but rule-safe option is a tonal fill (signal → hover #6D28D9 shading), which needs an unlock.
- The phone screen is small in the square frame; a closer crop on the handle during the lift would read better on a phone feed.

## v2 (2026-12-08, same evening)
**Founder:** "it is not even close to the level of polish this UI has ?" (on v1, against the Postiaux clip).

**Reference, now measured** frame by frame in-page (10.73 s, 1080 × 1080, static camera, dark phone cropped on a light studio backdrop):
- rest 0–1.6 · press and icon morph 2.05 · short lift 2.55 that falls back at 3.4 · second press 4.65 · full lift 5.15, aurora peaks 5.75 · release 6.05 (knob shrinks to a point of light that floats up) · "Sending…" reveals left to right 6.8 · edge glow 7.05–8.3 · point grows to a white disc 7.75 · check and the amount rolling up ~8.0 · Done 9.2.

**v2 build** (`hustlexp-lift-to-pay-preview-v2.mp4`, 10.8 s, −15.9 LUFS, peak −1.8 dBFS): rebuilt to those beats. White knob with the arrow → HustleXP bolt morph; an aurora and edge glow in violet and lavender; a light point; a white check disc; and the amount rolling up to $193.50.

**Departures from locks, for Sebastian to confirm or reverse:**
- Light on the phone screen (aurora, light point, edge glow) goes against "No glimmer, streak or glint on the phone screen" (V4) and the product no-glow rule. I made it because his note set the reference's polish as the bar.
- A light studio backdrop instead of the dark/violet field.
- The amount count-up the blueprint had dropped.

## v3 (2026-12-08)
**Founder (v2 review, 8/10):** "strive to exceed reference caliber make sure the animation after its fully slide is like this" plus a build brief for liquid distortion waves (Jakub Antalik, x.com/Jakubantalik/status/2122738787667349562).

**Second reference, viewed frame by frame:** a curved iridescent ring (pink, amber, blue) rises through the card from below, blurring as it passes (about 0.4 s). The card stays soft, then sharpens as the check arrives. An iridescent rim lingers on the card edge for about 1 s.

**v3 build** (`hustlexp-lift-to-pay-preview-v3.mp4`, 11.6 s, silent). Same lift as v2 with S1 and S4 applied. After release, a WebGL shader samples the sheet as a texture:
- **Processing:** two radial ripples from the release point (6.75 s, 7.45 s), amplitude 6 pt, width 30% of the card, with blur and an iridescent rim (purple → blue → amber → pink).
- **Success:** at 8.15 s, one brighter ring rises from below. The card blurs, then resolves; the light point becomes a pearl disc; the check pops 0.6 → 1.1 → 1; the amount counts up to $193.50; the iridescent edge rim peaks and decays by about 9.9 s (S2).
- **Done:** appears at 9.6 s.
- **Not done:** a 60 fps interactive React build (a video is the deliverable), and the reduced-motion fallback (no interactive page).

## v3.1 (2026-12-08)
Processing ripples thinned (rim 1.15 → 0.42, blur 8 → 4 pt; amplitude stays 6 pt) so the success ring carries the moment. Sebastian agreed: "I agree".

## v4 (2026-12-08)
**Founder:** "ok get it to a 9.5/10 with all the changes you desire the run a before and after comparison in the video". Claude scored v3.1 at about 7.5 against the references (Claude's eye only, no blind judge).

**Changes:**
- The count-up runs $181 → $193.50 instead of from $0.
- A receipt details card: Gutter cleaning / Dec 5, morning · Service quote $180.00 · HustleXP platform fee $13.50 · Card ···· 4242.
- Silver rim on the phone (the film's locked finish; S5 had been declined, and it's back under "all the changes you desire").
- The aurora becomes rising fog that climbs higher, with light under the knob.
- 5-sample motion blur on the fall-back, the release and the success ring.
- Still silent, per his sound choice.

**Outputs:** `hustlexp-lift-to-pay-preview-v4.mp4` (11.6 s) and `hustlexp-lift-to-pay-before-after.mp4` (2160 × 1080, v3.1 on the left, v4 on the right, in sync).

## Check colour A/B (2026-12-08)
Sebastian asked about a green check; Claude advised against it (Keep Register Round M: product wins in the mark's colours; status green only for status). A/B rendered: A dark check (v4), B violet check #7C3AED (`hustlexp-lift-to-pay-preview-v4-violet-check.mp4`, `hustlexp-lift-to-pay-check-ab.mp4`). Waiting on his pick.

## v5 (2026-12-08)
**Input:** Sebastian shared a "swipe to send" kit (UImaxxing, Yogi Suria). Claude ran it locally and captured it frame by frame, then proposed four ideas to borrow. Founder: "Should I build v5 with all four, yes with before/after switch".

**Licence:** the kit is free to use in end products, but not for republishing as source, and it says "don't feed it to a model". Sebastian left the licence question open, so v5 is Claude's own code, built from the captured frames. None of the kit's source is in this repo or on the vault page.

**v5 changes (ideas from the kit):**
1. The edge light settles into a slow breathing loop at rest (indigo → violet → lavender, with a touch of blue), not a decay.
2. The check is a gradient stroke in the mark's colours (#5B4BFF → #7C3AED → #B69CFF), drifting slowly. Proposed answer to the check A/B.
3. Bolt liftoff: on release, the bolt rises out of the knob as light, on a trail, and condenses into the light point. It sits behind a switch (`?lift=0` turns it off).
4. "Paying $193.50 to Redmond gutter business" types on letter by letter.

**Outputs:** `hustlexp-lift-to-pay-preview-v5.mp4`, `-v5-no-liftoff.mp4`, `-v4-vs-v5.mp4` (side by side) and `-liftoff-ab.mp4` (5.6–9.0 s).

## v6 (2026-12-08)
**Founder:** "how do we get the intro screen as appealing as this, and when swipe button reaches the max length it can be swiped looks super appealing" (a screenshot of the kit's intro). Claude captured the kit at full drag and listed what makes it work. Approved: "YES, execute with the before and after switch".

**Intro rebuilt full-screen on pure black:**
- "Confirm payment" at the top, then a centred stack: RG monogram, "To Redmond gutter business", $193.50 with dimmed cents, "Gutter cleaning · Dec 5, morning".
- Rows: Service quote $180.00 · HustleXP platform fee $13.50 · Card ···· 4242.
- A white "↑ Lift to pay" pill inside an outlined slot.
- Light rises from the foot and lower corners of the screen and breathes at rest.

**The lift:**
- The slot stretches up with the pill, and its caption goes "Keep going" (proposed) → "Release to pay".
- The rows and stack blur and dim as you push.
- At the limit the pill cools and gets a blue-white rim, with violet light gathering around it.

**After release:** the v5 sequence, re-anchored to the full screen. The bolt lifts off from the pill, so the trail is longer.

**Outputs:** `hustlexp-lift-to-pay-preview-v6.mp4` and `hustlexp-lift-to-pay-v5-vs-v6.mp4`. All Claude's own code; no kit source.
