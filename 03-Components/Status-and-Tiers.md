---
tags: [hustlexp, design, components]
---
# Status and Tiers

## Status pills  [repo colors, proposed mapping]
Pill, tint background + matching text colour. No dot and never a pulsing one (tell K13, [[AI Slop Tells]]). Always text, never colour alone. On dark surfaces use a low-opacity tint of the status colour and check the text contrast on the rendered pill.

| State family | Color | Examples |
|---|---|---|
| Needs you | Hustle orange (`#FFF1E6` bg / `#B45309` text) | Quote ready, Action needed |
| In progress | Info | Scheduled, In progress |
| Waiting on review | Warning | Ops review, Awaiting approval |
| Done | Success | Completed, Paid |
| Problem | Danger | Disputed, Cancelled, Payment failed |
| Neutral | `night` / `night.ink-dim` | Draft, Closed |

## Tiers  [repo]
Rookie `#94A3B8` · Grinder `#2DB7F5` · Pro `#A855F7` · Elite `#FFA51F` · Master `#FF3B6B`. Each has a `-text` value for AA text on light.

[proposed] Tier badges belong on provider profiles, provider dashboards and progress. Never next to money, quotes, disputes or legal states.

Related: [[Color]] · [[Chips and Pills]]
