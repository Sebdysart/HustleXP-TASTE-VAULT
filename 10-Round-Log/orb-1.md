---
title: Round Orb-1 — The intake orb at Hive caliber
date: 2026-12-09
tags: [hustlexp, frontend, intake]
status: active
---
# Round Orb-1

**Ask (Sebastian, 2026-12-09):** "what about our AI intake mascot on the webapp? Could you animate it make the the caliber of [Hive video 2]. It must be of this caliber OR exceeding".

**Today (hustleXPsiteFINAL main):** `src/features/get-help/conversation/IntakeOrb.tsx` + `.hx-orb` in `src/index.css` — a 22 px CSS violet sphere with two white pill eyes that blink and read side to side, shown only in the thinking row.

**Reference (Hive video 2):** an inflated glossy character whose face is the interface, persistent above the content, reacting at each step.

**Build:** `orb.js`, one WebGL fragment shader (ray-marched deformable sphere), no dependency:
- Material: deep violet core to lilac skin, subsurface glow through thin edges, glossy window reflection and two speculars, fresnel rim, violet halo; thin-film iridescence on the win.
- Face drawn on the surface (turns with the gaze): white pill eyes (blink, look, read), happy arcs, smile, check.
- Physics: jelly squash and wobble on tap and on state changes, breathing, hops; reduced motion = still.
- States: idle, listen, think, ask, happy, done. CSS orb fallback without WebGL.
- Preview places it large above the landing heading and docked (sticky) above the conversation; a proposal, since today's UI shows the orb only while thinking.

**Outputs:** `09-Prototypes/intake-orb/orb-1/` (preview page, orb.js, close-up 1:1 and flow 9:16 videos, states.png). Source in `11-Source/intake-orb/orb-1/`. Preview https://claude.ai/artifact/7Z4hxjLZBrjiPPGYEyGBnR.

**Proposed strings:** "Use an example", "Got it: two jobs. Is the TV mount already on the wall?", "Yes, it's up", "No, I need it installed", "Here's your request. Edit anything before you send it.", "Sent. Ops reviews every request before a business sees it." (pilot fact from the intake v2 spec). Reused: heading, subheading, placeholder, "Browse services", "Reading your message", "Working through the details", "Submit request".

**Checks:** Playwright desktop 1280 and phone 390, no console errors (software WebGL). Not run: real devices, critic/judge. Not in the site repo yet: a component for Martin waits for approval.
