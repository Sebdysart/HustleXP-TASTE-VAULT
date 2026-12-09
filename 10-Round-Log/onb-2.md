---
title: Round Onb-2 — Task-first onboarding with a living request card
date: 2026-12-09
tags: [hustlexp, frontend, onboarding]
status: active
---
# Round Onb-2

**Founder form on Onb-1:** 7/10. Welcome / sign-up / describe / send: all Tweak. Accepted S1 task first, S2 real steps, S3 walkthrough video. Declined S4. Least premium: "make feel as polished and interactive as" the two X posts below "but still match the component we made very well".

**References studied (frames pulled in the browser, not stored):**
- @Ayoubka_ 2130391294362943547: four SwiftUI apps where one object reacts physically to each action (suitcase packs itself, avatars burst out and can be dragged).
- @FarzadGodarz 2130331571395698836 (Hive A/B): example requests type themselves on the welcome screen with icon stickers; a persistent hero above changing sheets; the code screen hero reacts per digit; progress dashes.

**What changed [founder]:**
- Task first: welcome = example requests typing in bubbles with popping line-icon stickers; tap one and it flies into the composer.
- One request card rides through every screen on a spring (drag it, it springs back). Each answer flies from what you tapped into a new card row: When, Photos (your own via file picker, or two illustrated examples), Where.
- Sign-up moved after the task: "Save your request" → phone → code. Card's lock ring closes one sixth per digit.
- Light rule kept: black, quiet type, one white pill; light rises only at Verify and Lift to send; iridescent edge only on Request sent.
- Review rows now When / Where / Photos.

**Build:** `09-Prototypes/onboarding/onb-2/` (+ walkthrough-9x16.mp4, 39 s, recorded from the live prototype at 1/5 speed and re-timed). Source and recorder in `11-Source/onboarding/onb-2/`. Preview https://claude.ai/artifact/GBDMJGtdZGFuJYFxhMgphS (links back to Onb-1).

**Checks:** Playwright end to end at 393×852 and 1280×900, no console errors. Not run this round: critic and blind judge passes; real devices.
