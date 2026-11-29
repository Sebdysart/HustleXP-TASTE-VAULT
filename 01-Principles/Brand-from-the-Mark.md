---
tags: [hustlexp, design, principles, brand]
---
# Brand from the Mark

> **Landing and marketing pages: [[North Star Mode]] overrides this note where they conflict** (2026-11-24, after Sebastian rated the round 3 north star 4/10).

How the crystal bolt shapes the whole page, measured from `assets/hustlexp-mark.png` (2026-11-24). The rule in one line: **the page is the crystal; it never shows the crystal.** Colours, light and emphasis come from the mark. Its shape, angles and facets never appear as decoration.

Why the strictness: the "logo-pushed" v4 direction was rejected, and the facet strip and diagonal beams were removed as AI tells ([[Taste Principles]] → Rejected directions, [[DESIGN]] → Remove). Decorating with the logo looks generated. Building the system from it looks designed.

## What the mark is
![[hustlexp-mark.png]]

| Part | Measured colour | Hue | Lightness |
|---|---|---|---|
| Deep faces (in shadow) | `#3701E1` | 254° | 44% |
| Middle faces | `#7B1AFB` | 266° | 54% |
| Lit edges (bevel highlights) | `#E6B7FA` | 282° | 85% |

- **Light** comes from the upper left. The highlights are thin bevels along the edges, never washes across the faces.
- **Shape:** two identical blades turned 180° from each other (the mark is point-symmetric), joined by a near-flat crossbar. The outer edges run at about 43°, the inner edges at about 62°, and the crossbar tilts about 10°.

## What the system already takes from it
The v3 colours are the crystal at different brightness. Nobody planned it; now it's a rule.

| Role | Token | From the mark |
|---|---|---|
| Page background | `#07060B` (hue 252°) | The deep face at 3% lightness |
| Cards and raised surfaces | `#15121B` (260°), `#29272E` | The deep face, a step lighter |
| The one action | `#7C3AED` (262°) | The middle face |
| Active, focus, links | `#B69CFF` (256°) | The lit edge. Slightly cooler than the mark's `#E6B7FA`; keep `#B69CFF`, it's the tested, accessible value |

## The rules
1. **Lavender means "lit": active or ready.** Use it for the focus ring, links, the selected quote, the current step, the active tab, and the composer once it has understood the job. Never use it as decoration, a border on resting cards, or a background tint. People learn what it means within one scroll, and that consistency is most of what makes a page feel designed.
2. **One violet action per screen.** It's the middle face: solid, flat, no sheen ([[Color]]).
3. **Surfaces are deep faces.** Flat fills at hue 250–262°, separated by 1px `rgba(255,255,255,0.08)` borders, never by glows or gradients.
4. **One light direction: upper left.** Photos, 3D characters and product cards should all read as lit from the upper left. Check it when choosing images; never fake it with gradients, inner glows or highlight strokes.
5. **Crisp, not soft.** Crystal is cut. Radii stay 6–10px on controls and cards (16 on the composer). Pills are only for chips and status.
6. **The page follows the bolt's three parts:**
   - **Top blade, you ask:** the hero composer and services.
   - **The crossbar, the pivot:** the quote and its price breakdown, centred and calm, the one place the page pauses.
   - **Bottom blade, it gets done:** proof, the montage, the night-sky close.

   Like the mark, the two halves mirror each other: what you described at the top is what you see finished at the bottom. Use the same job (the bookshelf) from the composer through to the proof photo.
7. **Dusk to night.** The page's imagery runs from blue-hour dusk (the hero photos) through one shared grade (the montage) to night (the footer sky, which is the mark's deep violet). The page ends in the logo's colour without showing the logo. Photo grading: shadows lean toward hue 250–265°; warm window light is allowed as a small accent inside photos only.
8. **"Clear" is the brand word.** A crystal is clear, and the trust story is seeing the price first. Use "clear" deliberately in two or three places (a clear request, a clear price) and nowhere else, so it stays meaningful.

## Never
- Bolt shapes, lightning icons, zigzags, or 43°/62° diagonals as dividers, backgrounds or section edges.
- Facet textures, prism or crystal renders behind content, refraction effects, sheen sweeps across buttons.
- Gradient fills from the mark's colours (`--hx-brand-facet-gradient` is for the mark only).
- The mark more than twice on the landing page (nav and footer). The 3D bolt asset is for loading, 404 and empty states, not the landing page.

## The logo swap test
Mentally (or literally) replace the HustleXP mark with another company's logo. If the page still feels like it belongs to them, it fails: the brand lives only in the logo. A pass means that without the mark, the colour roles, the lit-means-active rule, the dusk-to-night arc and the bookshelf story still say HustleXP. This is gate A in [[Quality Scorecard]] → Gates for 10/10.

Related: [[DESIGN]] · [[Color]] · [[Taste Principles]] · [[Landing Page]] · [[Quality Scorecard]]
