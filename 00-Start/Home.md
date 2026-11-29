---
tags: [hustlexp, design, moc]
---
# HustleXP Taste Vault

This vault is the brief for any HustleXP design work: what the UI should look and feel like, the rules behind it, and the material to build from. The bar is Uber, DoorDash and Moov in polish and trust. The site must still be HustleXP: dark, electric violet, the crystal bolt.

**The contract is [[DESIGN]]** (`DESIGN.md` v3, the same file as in the repo). Where a note disagrees with it, DESIGN wins. Martin leads the UI work and decides the page backgrounds.

## Before any design session
## Full archive (GitHub)
This page is the front door: notes, principles, tokens, the copy deck and the key references. The full archive lives in the private repo **[Sebdysart/HustleXP-TASTE-VAULT](https://github.com/Sebdysart/HustleXP-TASTE-VAULT)**. It holds every design round's build, the briefs, the critiques, the blind-judge verdicts, the latest landing source, the montage and footer videos, and the before/after screenshots. The repo has no file limit and keeps the history of every Keep Register change. When the page and the repo differ, the repo wins.

Give the session this vault and have it read, in order:
0. [[Round Protocol]] and [[Keep Register]]: how a round runs, and what is locked. Locked items beat every other note and every critic.
   The round workflow is also packaged as the **`ui-design-rounds` skill** in Claude. Invoke it ("run a design round on …") and it reads this vault first.
1. [[DESIGN]]: what to keep, what to remove, the checks a pass must pass.
2. [[Taste Principles]]: the taste behind the contract, the do/don't table and the directions already rejected.
3. [[AI Slop Tells]]: the scanner's rule IDs, what each looks like here and its fix, and the visual checks the scanner can't do.
4. [[Design Skills]]: which skill to run for which job, and how.
5. Only what the task touches: tokens, components, surfaces, [[Reference Board]], [[Approved Assets]]. For the landing page: [[Landing Page]], [[Landing Copy Deck]], [[Brand from the Mark]], [[Layout and Spacing]], [[Landing Kit]], [[Product States v3]], [[Landing References]].
6. Score the result with [[Quality Scorecard]] before reporting.
7. [[Before and After]]: screenshot the same pages the same way afterwards.

## Map
- **Plan:** [[Upgrade Plan]] (objective, stages, motion)
- **Principles:** [[North Star Mode]] (landing page) · [[Brand from the Mark]] · [[Taste Principles]] · [[AI Slop Tells]] · [[Voice in UI]] · [[Quality Scorecard]]
- **Tokens:** [[Color]] · [[Type]] · [[Shape and Depth]] · [[Layout and Spacing]] · [[Motion]] · `02-Tokens/tokens.css`
- **Components:** [[Landing Kit]] · [[Buttons]] · [[Composer Input]] · [[Cards and Tiles]] · [[Chips and Pills]] · [[Status and Tiers]]
- **Landing page:** [[Landing Page]] (plan) · [[Landing Copy Deck]] · [[Landing North Star]]
- **Surfaces:** [[Customer Surfaces]] · [[Provider OS]] · [[Ops Console]]
- **References:** [[Reference Board]] · [[Landing References]] · [[Product States]] · [[Product States v3]] · [[Kit Lab 1]] (study only)
- **Design skills:** [[Design Skills]] · [[avoid-ai-design]] · [[Impeccable]]
- **Before / after:** [[Before and After]] (66 pages, 2026-11-19)
- **Assets:** [[Approved Assets]] · [[Asset Prompt]]
- **Prototypes:** [[Footer Scene]] (PR #33) · [[Landing North Star]]

## Confidence tags
- **[repo]** the value is in the code today (`Sebdysart/hustleXPsiteFINAL`).
- **[decided]** Sebastian signed off.
- **[proposed]** a taste call nobody has signed off yet. Accept, edit or delete it.

## Keeping the vault useful
Every note must help the next design output. When you change the vault:
- One note per topic. A decision goes into [[DESIGN]] or the matching note, tagged [decided]. Don't add a new note for it.
- A rejected direction gets one line in [[Taste Principles]] → Rejected directions, and its files are deleted.
- A built component gets a prototype note in `09-Prototypes`: status and PR, a standalone HTML copy, spec, behaviour, checks, before/after. Update the status when it merges or changes.
- Rejected images are deleted. Only approved assets, and assets with a named fix, stay.
- A prompt that worked goes into [[Asset Prompt]], and its lessons go into [[Approved Assets]]. Session reports stay in the project docs (`claude/…`), not here.
- Earlier versions of every file are in the artifact's version history.
