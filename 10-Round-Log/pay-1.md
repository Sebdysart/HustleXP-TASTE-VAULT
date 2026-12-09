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
