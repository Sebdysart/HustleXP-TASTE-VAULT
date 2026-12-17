---
title: /get-help revamp, round gh-2
date: 2026-12-16
tags: [hustlexp, design, get-help]
status: active
---

# /get-help revamp: gh-2

## Founder review of gh-1 (2026-12-16)
- **Score:** 5/10: "compared to reference caliber doesnt even close, so much text everwhere also."
- **Keep:** service tiles and picker.
- **Plumbing, Electrical and Auto help:** "Coming soon".
- **Accepted:**
  - services first on phone;
  - Enter sends;
  - a QR code for "Text a photo".
  - his own idea: "use the AI generated images instead of animated characters", for /get-help only.
- **Hero:** same layout, more polish.
- **Photos:** he generates the three missing ones from Claude's prompts (`08-Assets/get-help-tile-photos.md`).
- **Landing:** keeps its characters for now.

## Build
The source is in `11-Source/get-help/gh-2/` and the build in `09-Prototypes/get-help/gh-2/`. The preview is the same artifact as gh-1: https://claude.ai/artifact/YachaYUDaKmtRaXRqTF5gY.

**Copy cut hard.** These are gone:
- the lead;
- "Nothing is booked…";
- the step body lines;
- the trust lines (titles stay);
- the services subline;
- the illustrative note in How it works (the footer keeps it);
- the gutter detail line and "Proof photos sent";
- the cost FAQ's second sentence;
- the support card paragraph;
- the footer CTA's second clause.

The AI privacy line now appears once the composer is focused or has text, so it's still visible before Send. The cities read as one line of text.

**Composer:** a dark night surface with a 1px edge and a lavender ring on focus (the Composer-Input.md decided spec). Add photos is an icon button, and Enter sends on desktop (Shift+Enter adds a new line).

**Tiles:** generated photos with a legibility scrim. Coming soon tiles are greyscale at 62% opacity, sit last, and can't be clicked. Three photos are placeholders (Renovation: the fence still; Auto: the driveway truck; Electrical: TV mounting) until the founder's generations arrive.

**Phone:** services come before How it works.

**Footer:** on desktop, a QR code that opens a text to (425) 366-7639; on phone, the "Text a photo" button.

## Blind judge (gh-2, before its fixes)
- **Overall gap:** desktop −0.8, phone −0.4. On its own: "a clear step up, ~7", but "the desktop hero has no signature moment and the tiles look gloomy."

**Applied:**
- headline 68/40px;
- a brighter composer surface;
- phone meta lines aligned;
- a chip-row edge fade;
- How it works steps as one surface each, with 14–16px fragment type;
- tile photos +14% brightness with a lighter scrim;
- Coming soon tiles quieted;
- the cost answer shortened;
- the support card cut to its heading and button.

**Not applied:**
- **Tile descriptions and picker copy:** the founder locked the tiles and picker.
- **Cutting the trust row:** it's the page's one trust statement. Put to the founder as a suggestion.
- **Regenerating Painting:** it's on the founder's list as a suggestion.
