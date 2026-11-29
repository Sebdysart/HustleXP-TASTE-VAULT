# Round D system: one dark page from the crystal

The page is the crystal at night. One canvas from the nav to the legal line. Surfaces are the deep face at rising brightness. Violet is light coming through: two inset fields, the graded photos and the product's own violet. Nothing on the page is white except the input pill and text.

## Surfaces (the deep face, hue 252–262°)
| Token | Hex | Use |
|---|---|---|
| `--canvas` | `#07060B` | The page, every section, top to bottom. Never swapped. |
| `--inset` | `#0D0B14` | Recessed screens inside cards: the chat log, the request, the price breakdown, the footer card |
| `--card` | `#15121B` | Every in-flow card: service cards, bento tiles, the footer frame |
| `--raised` | `#1E1A28` | Every floating thing: chat panel, product states, chips over photos, quote cards |
| `--line` | `rgba(255,255,255,.08)` | Card borders, dividers |
| `--line-strong` | `rgba(255,255,255,.14)` | Floating-thing borders, outline chips and buttons, photo hairline |

## Violet (the mark's middle face)
| Token | Hex | Use |
|---|---|---|
| `--violet` | `#7B1AFB` | The mark's middle face, unchanged. White on it 6.2:1. The two fields (hero stage, business panel), the one primary button per screen, customer bubbles, progress segments done |
| `--violet-press` | `#6610E0` | Hover/pressed for the primary |
| `--lit` | `#B69CFF` | Lit = active: focus ring, links, current step, selected state, check marks |
| `--lit-tint` | `rgba(182,156,255,.14)` | Background of a lit chip or check |

At most two violet fields, both inset in the page margin with the panel radius: the hero stage panel and the business panel. No other section has a colour background.

## Ink
`--ink #F5F4F2` (titles, values) · `--ink-muted #D1CCD5` (body) · `--ink-dim #B5AFBD` (labels, captions; 7.9:1 on raised) · `--ink-quiet #8F899A` (the muted second line of section heads, large text only, 6:1 on canvas).

## Shape
- Radius: **12** controls inside product UI (inputs, small buttons, check boxes) · **20** cards and every photo · **28** panels (violet fields, footer frame) · pill for actions and chips.
- Border: **1px** everywhere. In-flow cards `--line`, floating things and photos `--line-strong`.
- Elevation, one token for every floating thing: `0 24px 48px -12px rgba(0,0,0,.55), 0 2px 6px rgba(0,0,0,.35)`.
- Photos: radius 20, a 1px `--line-strong` hairline drawn inside the edge, graded so their shadows fall to the canvas hue.

## Type (Manrope)
106 display (h1) · 64 section heads, second line `--ink-quiet` · 24 titles (tiles, services, FAQ questions, promises) · 18 body · 15 product UI (prices and the completion code are product numerals, sized by the product) · 13 captions and labels.

## Components
- **Primary:** violet pill, white 800 text. One per screen.
- **Secondary:** ink pill (`--ink` fill, canvas text), Uber's "Details". On service cards and nothing else that competes with the primary.
- **Outline:** 1px `--line-strong` pill, ink text. "Try the demo", nav.
- **Chip (one style):** 44px pill, 1px `--line-strong`, 15/700 ink; pressed = `--lit` border + `--lit-tint`.
- **Tag:** 22px, radius 6, 1px `--line-strong`, 12/700 `--ink-dim` ("Example").
- **Icons:** line icons, round caps and joins, 1.8 stroke on 24, 2 on 16; checks sit in a 22–24px `--lit-tint` circle in `--lit`.

## Rhythm
Sections are separated by space and scale, never by colour. Dusk to night: warm photos and the violet stage at the top, product in the middle, the second violet panel, then the night footer scene fading into `--inset`.
