---
title: Onb-11 — business-model round, chat intake, three heroes
date: 2026-12-09
tags: [hustlexp, onboarding, round]
status: awaiting-founder-score
---
# Onb-11

**Founder input.** "can we run this to enhance what we have and make sure its fully aligned with the business model". Form: Onb-10 scored 90. Look: C dark mode only. Intake: "Both, built side by side to compare". Accepted 1, 2, 3, 5, 6, 7; declined 4 (service-area message). Least premium: "i think it looks good but martin hates the hero?". Asked what Martin dislikes, founder replied "what do you think? we should do", so three heroes are built behind a switch.

**Brief (tagged)**
- [founder] Dark mode C only; A/B removed.
- [founder] Intake switch: Steps (fixed questions) / Chat (the orb asks the same questions as a conversation with big quick-reply buttons and a reply box, then a summary to confirm).
- [founder→Claude] Hero switch: Orb (face), Faceless orb (new `uFace` in orb.js, the face fades out), Bolt mark (the HustleXP mark with spring animations).
- [founder 1] Order: job → (photos) → sign-in → phone → code → address → review. Back from the address returns to the job, and an already-verified person skips sign-in.
- [founder 2, 3] Address screen lines on quote contents and verification.
- [founder 5] "Continue with Apple" first on sign-in (generic icon in the prototype; production uses Apple's own button).
- [founder 6] Optional, unticked text-message consent on the phone screen.
- [founder 7] Not-offered message for plumbing, electrical, caring for people or pets, and vehicle requests; Continue stays grey.

**Critic pass (1)** — fixes applied: Continue greys out for a not-offered request; consent copy with "from HustleXP", frequency, STOP and HELP; insurance line widened to "passed HustleXP verification, including proof of insurance"; new line "Every quote is reviewed by HustleXP before you see it."; address placeholder "Street address" and a full example street; steps variant shows a job recap with Edit on the sign-in screen; field fills raised to #2A2D31 so the input reads against the sheet; "Example" tags (12px) replaced by a 15px "Example photos" caption; status text "Code accepted" and "Sending your request…"; "Resend code" and "Change number".
- Dropped: a service-area line (founder declined item 4). Not needed: the critic measured Back at 37pt (it is 44pt in the DOM) and read the consent box as pre-ticked (the drive script had ticked it).
- For the founder (locked items): review-screen row labels about 4.4:1 in the v6 component; the Keep Register row for a no-fee first job contradicts "first-job offer stays out"; the native app's label "HustleXP customer fee" vs "HustleXP platform fee"; "Step X of N" varies (4 steps, 3 in chat).
- Critic's hero view: faceless orb reads most premium; face orb is the most functional and the most toy-like; the bolt reads as a logo splash.

**Checks.** Steps+orb, chat+faceless, chat+bolt at 393×852; chat+orb and steps+bolt at 375×667; the not-offered state. No console errors. Everything fits on the small phone after shrinking its top area (17% of the height).

**New strings (proposed):** Continue with Apple; Create an account to get quotes.; We'll text you a code to sign in.; the consent line; Quotes show the business price, the HustleXP platform fee and tax before you pay.; You can only pay businesses that have passed HustleXP verification, including proof of insurance.; Every quote is reviewed by HustleXP before you see it.; Review request; Street address; Code accepted; Sending your request…; Resend code; Change number; Example photos; the not-offered lines; the chat lines (Got it: …; When do you need it done?; Want to add photos? They help businesses see the job.; Here's your request:; Does that look right?; Yes, save my request; Change something; No problem.).

Preview: https://claude.ai/artifact/GBDMJGtdZGFuJYFxhMgphS
