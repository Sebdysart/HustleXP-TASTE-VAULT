---
tags: [hustlexp, design, components]
---
# Cards and Tiles

## Card on dark  [decided, DESIGN v3]
`#15121B`, 1px `rgba(255,255,255,0.08)` border, radius 10px, no shadow. Padding 16px on mobile, 20–24px on desktop. Title 15–16px/800, meta in `night.ink-dim`.
- No gradient fill, no glass, no coloured side-stripe, no glow.
- Only clickable cards have a hover state, and it changes colour, not position.

## Service card  [repo + proposed]
Keep today's service browser with the 3D trade characters (`assets/characters/`). The bar for restraint is Uber's explore cards ([[Reference Board]]): flat card, title plus one line, one consistently lit 3D object, one action. Avoid a wall of equal tiles: give the grid a clear order, and show "Currently unavailable" groups quietly.

## Record card (task, quote, job)  [proposed]
Header: title + status pill. Body: two to four facts as label/value pairs (when, where, scope, price). Footer: one primary action, one text action. The same anatomy for customer, provider and Ops, so a record feels like one object everywhere.

## Floating product card  [proposed]
A small card over a photo showing a real state ("Quote ready", "Scheduled"), built in code, never baked into an image. One soft shadow is allowed here.

Related: [[Shape and Depth]] · [[Status and Tiers]]
