---
tags: [hustlexp, design, tokens]
---
# Shape and Depth  [repo]

## Radius
| Token | Value | Use |
|---|---|---|
| `--hx-radius-control` / `rounded-field` | 6px | Inputs, selects |
| `--hx-radius-button` | 7px | Buttons |
| `--hx-radius-panel` / `rounded-card` | 10px | Cards, panels, sheets |
| `rounded-pill` | 9999px | Chips, status pills, avatars |

The /get-help composer keeps its own larger radius as the page's centrepiece.

[updated 2026-11-24: Home ignores these today. The hero button is 6px (the button token is 7), "Post a task" 8, the How it works step cards 14, its showcase 20, and the cards inside it 16 and 12. The tokens stand; the code moves (list for Martin)]

## Depth on dark  [decided, DESIGN v3]
- Canvas → card `#15121B` → raised `#29272E`. Three steps at most.
- Every step has a 1px `rgba(255,255,255,0.08)` border. [proposed] [updated 2026-11-24: dividers inside a section use the same 8%; the code mixes 5.5–20%] Shadows barely show on black, so depth comes from the surface step and the border.
- A soft shadow only on floating things: popovers, menus, dialogs. [updated 2026-11-24: the repo's `shadow-soft` uses `rgba(16,18,22,…)`, which is tuned for light pages and doesn't show on `#07060B`. Dark floating things need their own shadow token (open, Martin). Until then, the border and the surface step carry the depth]
- No glass (`backdrop-blur`), glow shadows or coloured side-stripes. One radius plus a soft shadow on everything is tell K2.
- Hover changes colour, never position: no lift on cards (tell M8).

## Layers  [repo]
sticky 30 · bottom bar 40 · header 50 · popover 90 · dialog 100 · picker 1000.

## Shadows in the repo
`shadow-card`, `shadow-soft`, `shadow-lift` and `--hx-shadow-glass` exist. `shadow-lift` (hover lift) and the glass shadow are on their way out; `shadow-soft` is for popovers.

Related: [[Cards and Tiles]] · [[Color]]
