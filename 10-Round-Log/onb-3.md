---
title: Round Onb-3 — Reference-caliber onboarding, A dark / B light
date: 2026-12-09
tags: [hustlexp, frontend, onboarding]
status: active
---
# Round Onb-3

**Founder form on Onb-2:** 5.5/10, all parts Tweak. Quote: "the actual UI is not even as close to those references i gave you? we need to reach reference caliber? the component animation is clean on the flow but the actual UI besides the UI you got from the v6 component is not even close to the reference flows".

**References (frames pulled in the browser, not stored):**
- Hive A/B (@FarzadGodarz 2130331571395698836): pastel sky, mascot hero above a sheet, progress dashes, choice list.
- @sofiabuilds 2130327082064625843: 3D clouds sky header, logo hero, bold headline, black pill, a sheet with a "what happens next" checklist.
- kitesmotion wallet onboarding with colour-shifting steps (@nickpyl): each step has its own gradient that blends into the next; current step expands, done steps collapse into a checklist; 600 ms.

**Diagnosis:** the gap was the locked light rule. All three references lead with a colourful hero area, bold type and illustrated objects; Onb-2 had black screens and quiet type. Founder unlocked it for onboarding and asked for both variants behind a switch.

**Build [founder]:**
- Sky header per step (A: Eastside night sky with a colour layer; B: daytime gradient with clouds), colours shift per step over 600 ms.
- Welcome: five 3D helpers burst out of the mark on springs, can be dragged and thrown; picking an example (chip or dragging a helper) makes that helper the hero. Placeholder types example requests.
- Steps: one sheet; the current step opens with an icon, bold title and controls; finished steps collapse to a checked row with the answer. Hero sits in the space above the sheet and hops on each answer; the code ring closes per digit around it.
- Bold type (Manrope 800), A white pill / B black pill. v6 review and send unchanged; B dims to black first.

**Outputs:** `09-Prototypes/onboarding/onb-3/` (index, engine, walkthrough-a/b-9x16.mp4 and sheets). Source and recorder in `11-Source/onboarding/onb-3/`. Preview https://claude.ai/artifact/GBDMJGtdZGFuJYFxhMgphS (A/B switch; links to Onb-1).

**Checks:** Playwright end to end, both variants, 393×852 and 1280×900, no console errors. Not run: critic and blind judge; real devices. Characters are 320 px sources, slightly soft at hero size on 3× screens.
