---
title: Round Onb-4 — Live 3D toolbox hero
date: 2026-12-09
tags: [hustlexp, frontend, onboarding]
status: active
---
# Round Onb-4

**Founder note on Onb-3:** "the 3D heros are terrible? they look way to 2d and static compared to the reference heros". Diagnosis: the references' heroes are real 3D in motion (Ayoub's suitcase packs itself; Hive's mascot changes expression); ours were 320 px stills sliding on springs. Founder chose "Live 3D toolbox that packs itself".

**Build:**
- `hero3d.js` (three.js 0.170, MIT): procedural toolbox in the clay style of the vault's rake, mower and cube. White body, purple band and lid, grey base, grips and handle; key light from the upper left (Brand-from-the-Mark), room environment reflections, soft contact shadow.
- Welcome: lid open with a hammer and a screwdriver inside; slow 3/4 sway; drag to spin with inertia, then it settles. Picking an example makes it hop.
- Steps: When drops a calendar block; Photos drops two photo cards (yard, room or furniture scenes to match the task); Address drops a map pin; the code step drops a padlock on the latch whose shackle lowers with each digit and snaps shut at six; the contents pack down and the lid closes.
- Verify: the box flies off, then the v6 review and send (B dims first). A/B variants and step sheet from Onb-3 unchanged.
- No-WebGL fallback: the flow runs without the toolbox.

**Outputs:** `09-Prototypes/onboarding/onb-4/` (page, engine, three.js files, walkthrough-a/b-9x16.mp4 and sheets); source in `11-Source/onboarding/onb-4/`. Preview https://claude.ai/artifact/GBDMJGtdZGFuJYFxhMgphS.

**Checks:** Playwright end to end, both variants, no console errors (software WebGL). Artifact viewer check: page and modules load; WebGL is off in that check, so the toolbox itself was not seen there. Not run: critic and blind judge; real devices.
