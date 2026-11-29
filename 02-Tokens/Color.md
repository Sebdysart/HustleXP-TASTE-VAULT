---
tags: [hustlexp, design, tokens]
---
# Color

Build with the existing repo tokens (`tailwind.config.ts`, `src/index.css`); [[DESIGN]] forbids a parallel token set. `tokens.css` here mirrors the repo for the viewer's Color page (at commit `86ab006`; check the repo before relying on a value). [updated 2026-11-24: rechecked against `dev` at `a0c8dc7`; the colour values are unchanged]

## The contract palette  [decided, DESIGN v3]
| Role | Value | Repo token | Rule |
|---|---|---|---|
| Canvas | `#07060B` | `--hx-surface-canvas` | Site background. Page backgrounds are Martin's call |
| Card | `#15121B` | — | Flat, 1px border. [updated 2026-11-24: no token in the repo, and Home doesn't use it; Home's cards are `#0B0A0F`, `#130F1C` and `#09080D`. Contrast is the same within 0.2] |
| Raised surface | `#29272E` | `night` | Popovers, raised panels |
| Border on dark | `rgba(255,255,255,0.08)` | — | Every card and panel edge; navbar and footer hairlines |
| Text | `#F5F4F2` | `night.ink` | Body and headlines on dark |
| Text muted | `#D1CCD5` | `night.ink-muted` | Secondary text |
| Text dim | `#B5AFBD` | `night.ink-dim` | Meta and labels. 8.7:1 on cards, 6.9:1 on raised [updated 2026-11-24: measured; it passes on every dark surface, so it's the floor for small text] |
| Signal | `#7C3AED` | `xp.dark` | The one primary action, flat fill. White text 5.7:1 (measured) |
| Signal hover | `#6D28D9` | — | 7.1:1 with white |
| Link and focus | `#B69CFF` | — | Links, the 2px focus ring, the active nav underline. 8.8:1 on canvas, 6.5:1 on raised [updated 2026-11-24: recomputed; 8.6 is the figure on `#0B0A14`] |
| Brand | `#A855F7` | `xp` | The logo family and the Pro tier only. Never body text |

## Status colours  [repo]
Success `#12B76A`, Danger `#C72D3A`, Warning `#F79009`, Info `#2E90FA`; each has a `-text` and a `-tint`. Status colours are for status only (emerald as decoration is tell SD8). Hustle orange `#FF7A1A` (text `#B45309`) is for "needs you" states only. Tiers: [[Status and Tiers]].

**On dark surfaces** [updated 2026-11-24: the vault didn't say]: the `-text` variants are tuned for light pages and fail on dark (success-text 3.7:1, hustle-text 4.0:1 on canvas). On dark, use the base colour as text: success 7.7, warning 8.6, info 6.2, hustle 7.7. Danger `#C72D3A` is only 3.7:1 on canvas, so on dark it's for icons and borders, not small text. Error text on dark needs a lighter red. [proposed] `#F97066` (7.3:1 on canvas, 5.3:1 on raised); needs a repo token (Martin).

## Being removed  [repo, see DESIGN → Remove]
`--hx-primary-gradient` and its hover, `--hx-grad-hero`, `--hx-grad-xp`, `--hx-brand-facet-gradient` as a fill, `--hx-cinematic-glow`, `radial-xp`, and the raw neons (`#FF4D9D`, `#22D3EE`, `#00E58F`) outside the mark.

## Light workspace tokens  [repo]
The repo also has light tokens (`bg #F5F4F2`, paper `#FAFAF8`, ink `#29272E`, `xp.text #6620C7` for violet text on light). Product pages are dark today; don't switch a surface to light without Martin.

## Rules
- Measure contrast on rendered pixels, not tokens, especially text over photos.
- Muted text keeps AA (4.5:1) on the surface it actually sits on.
- [updated 2026-11-24: Home sets text as white at 25–85% instead of the ink tokens] White at less than 46% fails 4.5:1 on every dark surface (48% on raised). Use the ink tokens. If an alpha is unavoidable, 50% is the floor for small text and 35% for large text and icons.
- Signal `#7C3AED` is 3.5:1 on canvas: never use it as text, including headline words. Brand `#A855F7` is 5.1:1 on canvas but 3.7:1 on raised.
- The full contrast matrix and the measured Home readings are in [[Layout and Spacing]] → Code reconciliation.
- One violet job per screen: the primary action. Links and focus use `#B69CFF`.

Related: [[Taste Principles]] · [[Shape and Depth]]
