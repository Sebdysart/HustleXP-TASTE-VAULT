---
tags: [hustlexp, design, components]
---
# Composer Input

The /get-help composer stays the page's centrepiece [decided, DESIGN v3]. It loses its tells, not its role.

## Target  [decided]
- A solid `night` surface with a static 1px border. On focus, a solid 2px `#B69CFF` ring. No glass, glow, `border-beam` or sweeping edge.
- One concrete example as the placeholder (for example "Mount a TV and hide the cables").
- The send button is muted until there is text, then flat signal `#7C3AED`.
- Mobile: no big empty gap under it; "Or browse services" starts on the first screen.
- One line of fine print with the headline when there is a condition: "Review a local business's quote before choosing and paying."

## Later: the hero moment  [proposed, after the removal passes]
A request card fills in as the person types, driven by the real parser (category, title, what's included), using the slow motion step (320ms). Only fields the intake actually captures.

## Today  [repo]
`hx-landing-composer` with `border-beam`: glass, an animated glowing edge and glow shadows (tells K3, C5, C11). Pass 1 on `feat/upgrade-pass-1-20261120` already removes them.

Not this: a white pill on a flat violet field (DoorDash) or Uber's stacked What/Where form. Both were superseded by v3 ([[Taste Principles]] → Rejected directions).

Related: [[Buttons]] · [[Customer Surfaces]]
