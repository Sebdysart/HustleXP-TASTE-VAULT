---
tags: [hustlexp, design, skills]
---
# avoid-ai-design

Our scanner of record. Version 0.5.0, MIT, https://github.com/funboy322/avoid-ai-design. A full copy is in this vault at `06-Design-Skills/skills/avoid-ai-design/`: [SKILL.md](06-Design-Skills/skills/avoid-ai-design/SKILL.md) · [detect.mjs](06-Design-Skills/skills/avoid-ai-design/scripts/detect.mjs) · [tells catalog](06-Design-Skills/skills/avoid-ai-design/references/ai-tells-catalog.md) · [aesthetic directions](06-Design-Skills/skills/avoid-ai-design/references/aesthetic-directions.md) · [DESIGN.md template](06-Design-Skills/skills/avoid-ai-design/references/design-md-template.md) · [LICENSE](06-Design-Skills/skills/avoid-ai-design/LICENSE.txt).

## What it does
- **The skill** (`SKILL.md`): audit a UI for AI-design tells, then rewrite them inside the existing design system. It has a detection-only mode.
- **The scanner** (`scripts/detect.mjs`, zero dependencies, Node 18+): finds the code-certain tells. A finding means "a default nobody chose", not "an AI made this". It can't judge palette weight, rhythm or hierarchy; those need the visual checks in [[AI Slop Tells]].
- Each file also gets a **stack**, the number of distinct tells in it. Six or more reads as a template.

## Install for a session
Copy `06-Design-Skills/skills/avoid-ai-design/` to `.claude/skills/avoid-ai-design/` in the repo (or the agent's skills folder). Or clone the GitHub repo at the version above.

## Run it
```
node <skill>/scripts/detect.mjs src                 # scan a folder (default: current folder)
node <skill>/scripts/detect.mjs src --min=P1        # only P0 and P1
node <skill>/scripts/detect.mjs src --json > f.json # machine-readable, for before/after diffs
node <skill>/scripts/detect.mjs --rules             # the rule table
node <skill>/scripts/detect.mjs --hook              # Claude Code PostToolUse hook (reads hook JSON on stdin)
```
Exit codes: 0 = no P0/P1, 2 = at least one P0/P1, 1 = error. It skips `examples/`, `fixtures/`, `stories/` and files marked `slop-example` unless given `--include-examples`.

## Keep a deliberate choice
- On or just above the line: `avoid-ai-design-ignore: C2`
- Anywhere in a file: `avoid-ai-design-ignore-file: SD1, SD4` (no IDs skips the whole file)

Ours: `C2` on the real primary button (violet is the brand). Page backgrounds are Martin's call, so their findings are excluded from counts rather than hidden with ignore comments.

## Our baseline
| Date | Scope | Findings | Notes |
|---|---|---|---|
| 2026-11-19 | Home + /get-help files | 41 (P0 4 · P1 24 · P2 13) | The numbers behind DESIGN v3 → Remove |
| 2026-11-20 | `dev` at 7348749, all of `src/`, `index.html`, `tailwind.config.ts` | **1,009 in 164 files (P0 169 · P1 561 · P2 279)** | Page backgrounds excluded (10 findings). Ops 333, shared components 177 (90 of the P0s). Top tells: SD4 370, C1 166, SD4d 164 |

The 2026-11-20 report and the per-line CSV are in project doc `claude/ai-slop-scan-2026-11-20.md` and on the design branch at `docs/design/ai-slop-scan-2026-11-20.md` and `docs/design/ai-slop-findings-2026-11-20.csv`.

## Pass gate (from DESIGN → Checks)
On every changed file: P0 = 0 and P1 lower than before, and no new tell anywhere. Then before/after screenshots at 390, 768 and 1440.

Related: [[Design Skills]] · [[AI Slop Tells]]
