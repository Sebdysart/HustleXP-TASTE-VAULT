---
tags: [hustlexp, design, skills]
---
# Design Skills

The skills we use to produce and check design work, and the ones we looked at and set aside. **Rule: one design skill per piece of work, two at most, and never two scanners on the same files.** Skills that each push their own defaults fight each other and the page drifts.

Every skill below reads a `DESIGN.md` at the repo root as a locked contract that outranks its own defaults. Ours is [[DESIGN]], so whichever skill runs, the brief wins.

## The stack
| Skill | Status | Use it for | Notes |
|---|---|---|---|
| **avoid-ai-design** 0.5.0 (funboy322, MIT) | **In use. Scanner of record** | Every removal pass and every audit. `detect.mjs` gives the before/after score | Full copy bundled in this vault: `06-Design-Skills/skills/avoid-ai-design/`. How to run it: [[avoid-ai-design]] |
| **frontend-design** (Anthropic, built into Claude as `anthropic-skills:frontend-design`) | Available | Direction for a genuinely new page or component, inside [[DESIGN]] | Not for removal passes: it adds, and those passes only subtract |
| **Impeccable** (pbakaus/impeccable) | Trial candidate, not run yet | Its rendered URL check (contrast, tiny text) on one area, to cover what our scanner can't see | Caveats and trial plan: [[Impeccable]] |
| **Hallmark** (nutlope, `sloplint`) | Evaluated 2026-11-19, not in use | A floor for a brand-new page or a full redesign | Its own rule says never run it on an existing design unless named. We upgrade in place, so it doesn't fit |
| **Cook** (looping critics) | Evaluated, not in use | — | Rounds of critique in one session are what made Kit Lab 1 drift. We split clone, tailor and critique into separate sessions instead |

## Which skill for which job
| Job | Skill | Plus |
|---|---|---|
| Remove tells from existing pages | avoid-ai-design only | Screenshot harness (`tools/shots/` on the design branch) for like-for-like before/after |
| Audit a page or area | avoid-ai-design `detect.mjs`, then the visual checks in [[AI Slop Tells]] | Impeccable's URL check, if the trial keeps it |
| Clone a reference component | No skill. The clone method in [[Kit Lab 1]]: rebuild 1:1, overlay, difference-check | — |
| Tailor an approved clone, or design a new component | frontend-design, inside [[DESIGN]] and the tokens | avoid-ai-design scan on the result |
| Generate images | No design skill. [[Asset Prompt]] and its lessons in [[Approved Assets]] | — |
| Write page copy | copywriting (Anthropic): diagnose first, claims must be supportable, no AI tells | Result goes into [[Landing Copy Deck]] with a claims source |
| Score any design output | No skill: [[Quality Scorecard]] | Screenshots at 390 / 768 / 1440 |

## Rules we took from the skills
- From Hallmark: tint pure white and black toward the brand hue instead of `#FFF` / `#000`; every colour and font through a token; hero copy short (headline up to 7 words, one sentence up to 12, about 80 words per screen).
- From avoid-ai-design: the brief wins. Keep a deliberate choice and mark it with an ignore comment so the scanner stops flagging it (ours: `C2` on the real primary button).
- From frontend-design: spend boldness in one place per page (our hero moment), keep everything else quiet.

## Keeping this healthy
- When a skill updates, re-copy it into `skills/`, re-run the baseline and note the new version here.
- Adding a skill means removing one or proving it covers a gap the others don't. Write the gap down here first.

Related: [[avoid-ai-design]] · [[Impeccable]] · [[AI Slop Tells]]
