---
title: /get-help revamp, round gh-4
date: 2026-12-16
tags: [hustlexp, design, get-help]
status: active
---

# /get-help revamp: gh-4

**Founder review of gh-3 (2026-12-16):** 7/10. He kept the violet hero as the default; the dark variant is retired. He left "weakest" blank. He accepted four suggestions:
- a service icon strip on the hero edge;
- tile titles at the bottom;
- violet in the footer CTA;
- applying friendly dark to the homepage next.

## Build
- **Source:** `11-Source/get-help/gh-4/`. **Build:** `09-Prototypes/get-help/gh-4/`. **Preview:** same artifact.
- **Service strip:** a white card holding the six live service groups, each with a violet line icon. It overlaps the bottom edge of the violet field, which now stops at the strip's middle. This is the bridge from the hero into the dark page, as in the founder's light preview.
  - Each icon opens the same picker as its tile.
  - It shows 6 across on desktop and as a 3×2 grid on phone.
  - The Coming soon groups aren't in it.
- **Tiles:** title and caption sit at the bottom left over a dark fade. The arrow, and the Coming soon or selected tag, move to the top right.
- **Footer CTA:** the hero's violet facets come down into the night sky behind "Prefer to text?" and fade out before the lake. The footer still blends into the page and is never boxed.
- **Hero switch:** removed; violet only.

## Checks
- No console errors.
- No horizontal overflow at 375–1440.
- Picker focus and Escape work.
- Reduced motion works.

## Next
Friendly dark on the homepage (accepted). It's a separate landing round with its own form. The landing hero and sections are locked, so the founder has to say which locks the friendly-dark pass may touch.
