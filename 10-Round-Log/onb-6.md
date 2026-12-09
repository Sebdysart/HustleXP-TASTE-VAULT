---
title: Round Onb-6 — Intake orb as the onboarding hero, scored against Hive
date: 2026-12-09
tags: [hustlexp, frontend, onboarding]
status: active
---
# Round Onb-6

**Ask:** "Now implement into the mobile onboarding prototype must exceed overall caliber of [Hive A/B] these onboarding in every metric by up too 120%".

**Build:** the intake orb (`orb.js`, one WebGL shader, no dependency) wrapped by `orbhero.js` as the onboarding hero; three.js removed from onboarding.
- New orb faces: talk, six code slots, asleep; done = happy eyes + check mouth + iridescent rim; bigger eyes with a glint; cheek blush.
- Welcome: the orb says example requests; each pops out as a bubble with a sticker; tap one to use it (it flies into the orb's composer).
- Steps: orb docks above the sheet; four step icons orbit on a dotted track (current lit, done violet with check); each answer flies into the orb, which swallows it and smiles.
- Account: listens and nods per digit; code fills on its face; verify = asleep + swirl under the commitment light; flies off into the v6 send.
- Sheet tidy-ups from judge notes: full-width option list, phone field, compact done rows, violet done badges, readable verify pill, Continue anchor on When.

**Scoring (blind):** 13 Hive frames (A and B videos) + 13 ours (A and B), framed alike, shuffled with random ids, judged by a fresh agent each round on 8 metrics. Keys and scores in `09-Prototypes/onboarding/onb-6/judge/`.

| Metric | R1 | R2 | R3 |
|---|---|---|---|
| hero craft | 108% | 104% | 109% |
| hero expressiveness | 116% | 106% | 112% |
| type hierarchy | 136% | 125% | 131% |
| colour & atmosphere | 113% | 107% | 114% |
| layout & spacing | 117% | 109% | 118% |
| polish | 121% | 118% | 119% |
| distinctiveness | 109% | 102% | 116% |
| step clarity | 127% | 120% | 128% |

Fixes between R1→R3 came from the judges' notes. Judge spread is about ±0.5 per screen, so read ratios, not raw scores. Stills only: motion is not in these numbers.

**Behaviour (counted from the clips):** hero states Hive ≈ 6 (smile, wide eyes, happy, ****, check, asleep) vs ours 12 (idle, look-follow, tap squish, listen, nod, talk, ask, happy, code, done, verify asleep, swallow); direct touch Hive 0 visible vs ours 2 (pull/tap the orb, tap a bubble); per-input reactions Hive 1 (code) vs ours 3 (keystroke nods, code digits, swallowed answers).

**Outputs:** `09-Prototypes/onboarding/onb-6/` (page, engine, orb.js, orbhero.js, walkthrough-a/b-9x16.mp4 and sheets, judge/). Preview https://claude.ai/artifact/GBDMJGtdZGFuJYFxhMgphS.

**Not checked:** real devices; motion judged only by me.
