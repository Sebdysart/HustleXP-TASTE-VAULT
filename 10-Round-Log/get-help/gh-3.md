---
title: /get-help revamp, round gh-3
date: 2026-12-16
tags: [hustlexp, design, get-help]
status: active
---

# /get-help revamp: gh-3 (friendly dark)

## Founder review of gh-2 (2026-12-16)
- **Score:** 6/10. "like the direction were going going but doesn't look as welcoming and friendly as this light mode."
- **Light reference:** his own "HustleXP: bold violet preview" (https://claude.ai/artifact/5zXB9d4v6RQgVvoSKv5YAU), saved in `05-References/get-help/founder-light/`.
- **Clarified:** "i like dark mode but i just want it to be as freindly and welcoming as this light mode".
- **Locked:** hero + composer, How it works, FAQ, and footer + QR, on top of the tiles and picker.
- **Accepted:**
  - a hero signature moment;
  - one-line tile captions on desktop;
  - a new Painting photo;
  - cutting the trust row.

## What makes his reference friendly, and how gh-3 carries it into dark
1. **A bold violet field with flat facets** (#5B21B6 with #3C0F94, #7C3AED and #8B5CF6 planes on the mark's slant) behind the nav and hero. These are hard-stop facets, not blends, which fits the Keep Register's "flat facets" texture.
2. **A white composer** on the violet, with a soft shadow, a dark "Send" pill once there's text, and outlined white chips. The nav button turns into a white pill over the violet.
3. **Heavier, rounder display type.** Geist is re-subset to the 480–800 weight range (`geist-480-800.woff2`). The headline and section heads now sit at about 720; they were 560.
4. **Signature moment (desktop):** two framed, tilted job frames flank the composer: the approved gutter clip, playing on a loop, and the founder's warm cleaner photo.
5. **How it works** sits on a tinted band (#120D1E) with solid violet numbers in 40px circles, as in the reference.
6. **Warm tile photos.** Cleaning, Handyman and Painting now use the founder's own dusk photos (cleaner, TV mounting, painter). His movers and leaves photos were not used: they show a Carhartt-style patch, and the bags read "YARD WASTE" (Keep Register trust rules). The tiles also get bigger, bolder titles, one-line captions and white arrow buttons.
7. **Trust row cut.**

The rest of the page stays dark (#0C0914 canvas). A switch sits at the bottom: Hero: Violet / Dark (`?hero=dark`).

## Still to come
- The photo prompts drop to two: Renovation and Electrical. Auto is Coming soon and keeps its placeholder until the founder decides. Painting is solved by his painter photo.
- A blind judge pass on gh-3 is running. Its brief is `brief-judge-3.md`.

## Blind judge (gh-3)
- **Overall gap:** −0.5 on desktop and phone (gh-2 was −0.8 and −0.4). gh-3 beats the live page by 2 to 4.5 points in every section.
- **Violet hero vs dark:** violet is clearly stronger, by 1 point on desktop and 1.5 on phone. The judge recommends keeping violet and retiring the dark variant.
- **Welcoming?** "Not yet, but close in the first screen": the page drops back to near-black below the hero.

### Applied
- Send is now a solid ink pill, never shown as disabled. Sending an empty box shows a prompt to describe the job.
- The surfaces below the hero are warmer: canvas #0F0B18, band #191128, fragments #221A33, support card #1D1830.
- The tile scrim is stronger at the top left, where the titles sit, so they read over busy photos.
- On phone, each step's number and title now sit above its own card, with 32 px between steps.
- Content bug: the "Fix a faucet" chip offered plumbing, which is Coming soon. It's now "Rake leaves", which fills "Rake and bag the leaves in my backyard" (Onb-3 string).

### Not applied (locks)
- Tile titles at the bottom left: the tile layout is locked.
- A service strip overlapping the hero edge: a new section.
- Moving the Coming soon pills.

All three go to the founder as suggestions.
