---
tags: [hustlexp, design, tokens]
---
# Type  [repo]

**Manrope** variable (200–800), self-hosted at `/fonts/manrope-variable.ttf` (OFL); a copy is in `assets/fonts/`. Mono: JetBrains Mono. No second display face (a condensed face was tried and dropped with v3).

| Role | Size | Weight | Line height | Tracking |
|---|---|---|---|---|
| `hero` | clamp(2.625rem, 4.5vw, 4rem) | 800 | 1.12 | −0.04em |
| Section heading [proposed] | use `h1` | 800 | 1.12 | −0.04em |
| `h1` | clamp(2rem, 3vw, 3rem) | 800 | 1.12 | −0.04em |
| `h2` | clamp(1.3125rem, 2vw, 1.625rem) | 800 | 1.25 | −0.025em |
| `label` | 0.8125rem | 700 | 1.2 | 0.005em |
| Body | 1rem (16px minimum on mobile) | 400–500 | 1.55 | 0 |

[updated 2026-11-24: checked against `dev` at `a0c8dc7`. Nothing uses `text-hero`: the home H1 sets its own clamp(2.5rem, 4.5vw, 3.75rem), line height 1.08 (`Hero.tsx:327`). Landing section headings had no role; they set clamp(2.2rem, 3.7vw, 3.5rem) with line height 1.02 (35–53px). The `h2` token (21–26px) is a card or panel title, not a section heading, so section headings use `h1` (32–48px). Phones get 14px body text in several places, and FAQ answers use line height 2.0. Full table: [[Layout and Spacing]] → Code reconciliation]

## Rules
- [decided] Headlines one colour, sentence case, 3–7 words.
- [decided] Labels sentence case and untracked. Tracked all-caps labels and eyebrows are removed (tell SD4); one shared label style replaces them.
- [proposed] At most two weights per component (for example 800 title + 500 body).
- [proposed] Money and quote numbers use `font-variant-numeric: tabular-nums`.
- [proposed] Mono only for IDs, codes and Ops data, never in customer copy.
- [proposed] [updated 2026-11-24: the footer sets 10–12.5px text, smaller than any role here] Nothing customer-facing is smaller than `label` (13px). Footer links and the legal row included.
- Menu scale measured from Moov (Kit Lab 1): item title 15/600/line 20, description 13/500/line 18, group label 13/500 untracked.

Related: [[Color]] · [[Voice in UI]]
