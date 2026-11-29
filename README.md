# HustleXP Taste Vault

This is the design source of truth for HustleXP's UI and UX. It holds:
- principles, tokens, components and surfaces;
- the copy deck;
- the reference library;
- every design round's builds, briefs, critiques and blind-judge verdicts;
- the latest landing-page source.

**Front door:** the [Taste Vault page](https://claude.ai/artifact/LGLutoFLphg7mAkReeAAZs) is the fast, shareable view of the notes and key references. This repo is the full archive. When the two differ, this repo wins.

**How work happens here:** the `ui-design-rounds` Claude skill runs each design round. Read these first, in order:
1. [`00-Start/Home.md`](00-Start/Home.md)
2. [`00-Start/Round-Protocol.md`](00-Start/Round-Protocol.md), which describes how a round runs.
3. [`00-Start/Keep-Register.md`](00-Start/Keep-Register.md), which lists what is locked. Locked items beat every other note and every critic.

## Layout

| Folder | What's in it |
|---|---|
| `00-Start/` | Home, Round Protocol, Keep Register, upgrade plan |
| `01-Principles/` | North Star Mode, Brand from the Mark, Quality Scorecard, Taste Principles, AI-slop tells |
| `02-Tokens/` | Color, type, spacing, motion tokens |
| `03-Components/`, `04-Surfaces/` | Component notes, the Landing Copy Deck |
| `05-References/` | `landing/` section references at 1440 and 500, and motion clips; `external/` founder board; `product-states/`; Motion library notes |
| `06-Design-Skills/` | Design skills used by the builders |
| `07-Before-After/`, `08-Assets/` | Before/after notes, the approved-assets list |
| `09-Prototypes/` | Every build. The landing rounds are in `north-star-v2/a` to `p`; `*-pre` holds the state before each fix pass |
| `10-Round-Log/` | `briefs/` (what each builder was asked), `critiques/`, `judges/` (blind verdicts and scores), `research/` |
| `11-Source/round-p/` | Source of the latest landing build: `src.html`, `style.css`, `demo.js`, `build.py`, the `prod/` build, and the motion diagnosis |
| `assets/` | Characters, fonts, montage clips, `vendor/motion` (Motion, MIT) |
| `tools/regress.py` | Per-section regression capture and compare |

## Rules
- Never push product code here. This repo is design records only.
- Generated people are never presented as real customers.
- No real brand logos in assets.
- Quotes from real reviews stay verbatim.
- New copy goes into the Landing Copy Deck as *proposed* until the founder approves it.
