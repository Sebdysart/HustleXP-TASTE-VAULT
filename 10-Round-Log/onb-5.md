---
title: Round Onb-5 — The pill character
date: 2026-12-09
tags: [hustlexp, frontend, onboarding]
status: active
---
# Round Onb-5

**Founder note on Onb-4:** "The hero is still trash? Not even close to this caliber" with Hive video 2 (@FarzadGodarz 2130331571395698836/video/2).

**What video 2 shows (frames pulled in the browser, not stored):** an inflated, glossy pastel speech-bubble character with a face. It floats above a sheet; example requests pop out of it with icon stickers; on the code screen its face turns into the code (****), then it turns green with a check. Material: soft, puffy, glossy, a sparkle.

**Diagnosis:** the toolbox was a hard-edged matte prop with no face and no state of its own. The reference's hero is a character and it is the interface.

**Build:** `mascot.js` — "the pill": the v6 white pill inflated into a glossy lilac character (our own shape, no tail, so it is not Hive's bubble).
- Material: puffed rounded box, lilac top-to-bottom gradient, clearcoat + sheen, blurred room reflections, faint emissive glow, twinkling sparkle, soft shadow. Neutral tone mapping keeps the pastel.
- Face: eyes follow the pointer and blink; happy = ^ ^ arcs with blush; listening = flatter smile, eyes down.
- Modes that replace the face: typing dots (while examples type), six code dots that fill per digit, a check with iridescent skin on the win.
- Touch: tap or pull and it squishes like jelly, follows the drag, then squints.
- Flow wiring: welcome typing → dots; pick → happy; each answer → happy hop; phone → listening; code → dots fill; six → check + iridescent; verify → flies off; v6 send.

**Outputs:** `09-Prototypes/onboarding/onb-5/` (page, engine, mascot.js, three.js files, hero-closeup-1x1.mp4, hero-states.png); source in `11-Source/onboarding/onb-5/`. Preview https://claude.ai/artifact/GBDMJGtdZGFuJYFxhMgphS (A/B, links to Onb-1). Full walkthrough videos held until the founder approves the hero.

**Checks:** Playwright end to end, both variants, no console errors. Not run: critic and blind judge; real devices.
