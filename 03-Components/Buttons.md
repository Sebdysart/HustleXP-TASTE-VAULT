---
tags: [hustlexp, design, components]
---
# Buttons

| Variant | Look | Use |
|---|---|---|
| **Primary** [decided] | Flat `#7C3AED`, white text, hover `#6D28D9`, radius `--hx-radius-button` (7px). No gradient, sheen, glow or shadow | The one main action per view. Mark it `avoid-ai-design-ignore: C2` |
| **Secondary** [decided] | Transparent or `#15121B`, 1px `rgba(255,255,255,0.08)`–`0.16` border, `#F5F4F2` text | Every other action, including the header's "Post a task" when the hero has the primary |
| **Text link** | `#B69CFF` text, underline on hover | Inline and tertiary actions |
| **Danger** | Danger red, outline unless the action is the irreversible primary | Cancel, delete, dispute |

## Rules
- 48px tall where there is room, never under 44px.
- The label is the outcome, in sentence case, and must exist in the code ([[Voice in UI]]).
- No arrow glyph welded to the label ("Review quotes →", tell CP3). An icon-only round send button inside the composer is the one exception.
- Press: colour plus a 1px scale-down, 120ms. Hover: colour only. Focus: 2px `#B69CFF` ring, 2px offset.
- The composer's send button is muted until there is text, then signal.

Related: [[Color]] · [[Motion]]
