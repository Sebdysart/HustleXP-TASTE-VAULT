---
title: Onb-8 — any-age pass
date: 2026-12-09
tags: [hustlexp, onboarding, round, accessibility]
status: awaiting-founder-score
---
# Onb-8

**Founder input.** "is it boomer proof any age should be able to go through this flow without getting overwhelmed", then "Yes execute any age should be able to go through the flow with ease". The v6 component was unlocked for an accessibility fallback (logged in the Keep Register).

**Fixes (from the Onb-7 audit)**
1. Send: a tap, Enter/Space or screen reader now sends; the pill rises by itself. Swipe still works. Label "Tap or swipe up to send".
2. Welcome: no cycling speech bubbles. Four still example buttons (Assemble furniture, Move a couch, Deep cleaning, Yard cleanup) under the field.
3. The first button says "Continue". A greyed button now shakes the field, focuses it and shows what to do ("Type what you need, or tap an example.", per screen).
4. Text and contrast: body 16–18px, smallest text 15px; placeholders 7.2:1 (dark) and 5.0:1 (light), were 3.3 and 2.4; light links 7.1:1, were 4.2.
5. Back is a 44px button with the word "Back".
6. "Step X of 4" above the dashes.
7. Also: the code checks itself once all six digits are in; plainer copy ("The address where the work happens.", "We texted a code to …", "Checking your code…"); every control is a keyboard/screen-reader button; inputs are 16px so iOS doesn't zoom; on small phones (under 760pt tall) the welcome subline hides so everything fits.

**Checks.** Dark and light at 393×852 and light at 375×667 walked end to end, including tap-to-send; no console errors. Contrast measured.

**New strings (proposed, not in the copy deck yet):** Continue; Or tap an example; Pick one.; The address where the work happens.; We texted a code to …; Checking your code…; Tap or swipe up to send; Let go to send; the per-screen help lines.

Preview: https://claude.ai/artifact/GBDMJGtdZGFuJYFxhMgphS
