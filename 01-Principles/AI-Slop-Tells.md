---
tags: [hustlexp, design, principles, audit]
---
# AI Slop Tells

The checklist for every pass. The first table is what the [[avoid-ai-design]] scanner finds in code; the second is what only a rendered screenshot shows. Fixes come from [[DESIGN]] → Remove.

## Code tells the scanner finds
Counts are from the scan of `dev` at 7348749 (2026-11-20, page backgrounds excluded): **1,009 findings in 164 files, P0 169 · P1 561 · P2 279.**

| ID | Tell | How it shows up here | Fix | Count |
|---|---|---|---|---|
| SD4 | Tracked ALL-CAPS labels | "BUSINESS DASHBOARD", "OPEN QUOTES", Hero eyebrow | Sentence case, untracked, muted. One shared label style fixes most | 370 |
| C1 | Purple/indigo gradient (P0) | `--hx-primary-gradient`, `grad-hero`, card and tile fills (82 in `index.css`) | Flat surface or flat `#7C3AED` | 166 |
| SD4d | Middle-dot meta strings | "Saturday · 2:00 PM", "2 workers · Vehicle" | Commas or separate elements | 164 |
| SD8 | Emerald as an accent | Green used next to violet as decoration | Green only for real success states | 49 |
| K4 | Coloured side-stripe on cards | Violet or green left border | Remove; use a status pill or text | 46 |
| I3 | Worn Lucide set, sparkle glyphs | Sparkles, Zap, decorative ArrowRight | Remove decoration; keep functional icons | 36 |
| K13 | Pulsing status dot | Animated "live" dots | Static, or text only | 34 |
| K3 | Glassmorphism | `backdrop-blur` panels, nav, modals, `MobileCTABar` | Solid `night` surface, 1px border | 32 |
| CP3 | Arrow glued to a CTA | "Review quotes →", "Open task →" | Plain label | 29 |
| C2 | Violet primary buttons | Every violet button | **Keep** on the real primary (`avoid-ai-design-ignore: C2`); others become secondary | 22 |
| SD5 | One accented headline word | "list, **handled.**" | Whole headline one colour | — |
| C5, C11 | Glow shadows, orbs, `border-beam` | The /get-help composer edge | Static 1px border; 2px `#B69CFF` focus ring | — |
| M4, M8 | Ambient motion, bounce easing, hover lift | `drift-*`, `kenburns`, `float-soft`, `xp-pulse`, card lifts | Static; see [[Motion]] | — |
| L10 | Shader, aurora, grain, faint grid | `ShaderBackground`, `bg-grid-faint`, `radial-xp` | Page backgrounds are Martin's call; elsewhere remove | — |

The full rule table: `node 06-Design-Skills/skills/avoid-ai-design/scripts/detect.mjs --rules`. The full catalog with reasoning: `06-Design-Skills/skills/avoid-ai-design/references/ai-tells-catalog.md`.

## Visual tells only a screenshot shows
Check these on the before/after pairs ([[Before and After]]) at 390, 768 and 1440:
| Tell | Check |
|---|---|
| Violet doing more than one job | Count violet things per screen. More than the primary action, links and focus is too many |
| Everything the same weight | Squint: one thing should lead (headline or primary action), then content, then chrome |
| Rows of equal tiles with one-line blurbs | A clear size hierarchy, or a Moov-style list |
| Centred everything, big empty gaps | Content starts on the first screen; /get-help services start above the fold on mobile |
| 3D renders or photos that don't match | Same light, same accent rule, same family across a page |
| Vague reassuring copy | Every promise has its condition right under it ([[Voice in UI]]) |
| Text over photos | Measure contrast on the rendered pixels, not the tokens |
| Invented trust | No ratings, counts, guarantees or faces presented as real people |

Related: [[Taste Principles]] · [[Design Skills]]
