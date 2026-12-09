---
title: Round Onb-1 — Customer onboarding on the v6 foundation
date: 2026-12-09
tags: [hustlexp, frontend, onboarding]
status: active
---
# Round Onb-1 — Customer onboarding

**Ask (Sebastian, 2026-12-09):** prototype an onboarding that matches the Lift to pay v6 component, which becomes the foundation for the app revamp. Answers: customer onboarding first; lock the app-wide light rule.

**Rules applied [founder]:** pure black screens, quiet type, one white pill per screen. Rising light only at commitments (code verify, sending the request). Iridescent edge only on wins (Request sent). The review/send step reuses the v6 engine unchanged except configurable strings.

**Build:** `09-Prototypes/onboarding/onb-1/` (index.html + engine.html), source in `11-Source/onboarding/onb-1/`. Preview: https://claude.ai/artifact/GBDMJGtdZGFuJYFxhMgphS

**Screens:** welcome → create account (phone / email / Google) → phone → six-digit code (light rises on verify) → describe task → "When do you need help?" chips → review request in the v6 engine → lift to send → Request sent.

**Compressions vs the real app:** schedule, photos and service-address steps are folded into one chip step and a fixed "Redmond, WA". Sign-up comes before the task description, as in the app today.

**Checks:** Playwright run end to end at 1280×900 (framed) and 393×852 (phone), no console errors. Not checked: real devices.

**Open for the founder form:** score, per-screen Keep/Tweak/Rework, least premium, and suggestions (deferred sign-up, lift vs tap for the request commit, walkthrough video).
