---
tags: [hustlexp, design, prototype]
---
# Footer Scene

**Video:** the 15s montage, cut v6 (2026-11-22): pressure washing, painter, drilling, mover, then the customer-and-provider fence conversation. It's 1470×490 (3:1), under the same file names on PR #33, so the code didn't change. The 3:1 video fills the desktop band exactly and is centre-cropped on the 5:2 and 21:9 bands. v1 (the golden-hour street) was rejected as "super AI". Details: [[Approved Assets]] → Footer.

**Status:** built, draft [PR #33](https://github.com/Sebdysart/hustleXPsiteFINAL/pull/33) into `dev`, branch `feat/footer-scene-20261121`. Martin reviews and merges. Not yet tested on Safari or an iPhone.

**Open the prototype:** [footer-scene.html](09-Prototypes/footer-scene/footer-scene.html). It's a standalone copy of the built footer: CSS copied from `src/index.css` on the PR branch, and the same video behaviour in plain JS. The controls switch between the public (scene) and signed-in (plain) variants and simulate reduced motion. Resize the window for the 390, 640 and 1024px layouts. Links are inert.

![[after-footer-home-1440-loop.webp]]

## What it is
One framed footer card on every page.
- **Public pages** (`/`, `/about`, `/blog`, `/blog/:slug`, `/legal/*`, 404): a street-scene video across the top of the card, fading into it.
- **Signed-in, business, Provider OS and Ops pages:** the same card with no media.

Based on the Pinverst footer ([[Reference Board]]). We kept the framed card, the scene fading into it, quiet columns and one hairline. We left out the white card, the glass frame, the testimonial quote, the social icons and "Made with ♥".

## Spec
| Part | Value |
|---|---|
| Card | `#15121B`, 1px `rgba(255,255,255,0.08)`, radius 10px, max 1180px, no shadow. Sits on the existing `#0B0B10` footer background |
| Scene band | Video `footer-scene-v1` (webm, then mp4), `object-fit: cover`, `object-position: 50% 85%` |
| Band height | Whole frame (1470:630) under 640px, 5:2 from 640px, 3:1 from 1024px |
| Fade | Neutral mask over the bottom 30% of the band, into the card. No violet |
| Pause button | Top right. 44px hit area, 32px chip `rgba(21,18,27,0.88)` with a 1px border. Label switches "Pause video" / "Play video" |
| Headings | 14px/600, `#F5F4F2`, sentence case, untracked |
| Links | 15px, `#D1CCD5`, hover `#F5F4F2` (colour only, 120ms), 44px tall |
| Description / location | 15px `#D1CCD5` / 14px `#B5AFBD` |
| Bottom row | 13px `#B5AFBD`, after a 1px hairline. "© year HustleXP" and "HUSTLR LLC" as separate elements, with "Built for real work in real places." on the right |
| Layout | Stacked on phones. Three link columns from 640px. Brand 2fr and links 3fr from 1024px |
| Motion | Feedback only, `cubic-bezier(0.2, 0, 0, 1)` at 120ms |

## Behaviour
- Nothing loads until the footer is about one screen away (IntersectionObserver, `rootMargin: 100%`). The video plays only while on screen.
- Reduced motion: the poster image only, with no video element.
- A paused video stays paused when you scroll away and back. If a browser blocks muted autoplay, the poster stays and the button offers "Play video".
- The video is `aria-hidden`, with no text over it. The people are AI-generated: never name, quote or rate them ([[Approved Assets]] → Footer).

## Checks (from the build report, `claude/footer-scene-report.md`)
- Scanner on the footer: P0 3 → 0, P1 1 → 0, no new tells.
- Contrast on `#15121B`: headings 16.84:1, links 11.73:1, dimmest text 8.67:1, focus ring 8.1:1. Nothing under 13px.
- 12 tab stops, all 44px, all with a visible focus ring.
- At 390px on `/legal/terms`, the bottom row clears the fixed mobile bar by 34px.

## Before and after
| Before (1440) | After, signed-in plain (1440) |
|---|---|
| ![[before-footer-home-1440.webp]] | ![[after-footer-dashboard-1440.webp]] |

| After, 768 | After, 390 |
|---|---|
| ![[after-footer-home-768-loop.webp]] | ![[after-footer-home-390-loop.webp]] |

The full set (Home, About, dashboard, business, Ops at 390, 768 and 1440, poster and loop states) is on the PR branch in `docs/design/footer-scene-2026-11-21/`.

## Open
- The porch handshake is fully in frame for only about 1.5s of each pass (the camera move in the source). The fix would be a new video with a static or slow sideways camera, which costs credits.
- `/get-help` shows no footer by design; `/earn` and `/business` redirect to sign-in.
- "Start earning" and "Register a service business" both go to `/business/signup`. Should one of them go?

Related: [[Approved Assets]] · [[Motion]] · [[Cards and Tiles]]
