---
title: HustleXP app design archive (App-17)
date: 2026-12-16
tags: [hustlexp, design, archive]
status: archived
---

# HustleXP core screens: archived design (App-17)

On 2026-12-16 the founder asked to save this design and archive it ("here you can save it and archive this design"). This folder is a frozen copy of App-17. Do not edit anything here. New rounds start from `11-Source/app/app-17/` in a new `app-18` folder.

## What's here
- `hustlexp-core-screens-app17.html` is the full prototype in one file, with fonts and images inlined. Open it in any browser. The chrome switches compare it against earlier rounds. Those earlier rounds (app1–app16.html) are not in this file; they are in `09-Prototypes/app/` and in the live preview.
- `source/` holds `app17.src.html`, `make17.py` (App-16 to App-17 edits) and `build17.py` (inlines the assets). The build reads assets from the round folders in `11-Source/app/` and the working directory, so rebuilding means running it from a copy of the App-17 working folder.
- `sheets/` holds the App-16 weakest-areas sheet and the App-16 vs App-17 before/after sheet.
- Live preview (private): https://claude.ai/artifact/8zzGJuzFaABSTWdD7bDcrC, version 1796971992-06c0.

## The design as archived
- **Canvas:** Night (#13111A) with the founder's speckle texture, violet-tinted at about a third strength, behind the glass only. Reading panels are solid. The pay panel is the one white surface.
- **Type:** Manrope for text. Geist Mono only for the completion code and the Dynamic Island.
- **Colour:** lavender #B69CFF for lit and active states, violet #6D28D9 / #7B1AFB on light.
- **Surfaces:** Liquid Glass controls. Sheets morph out of the pressed control.
- **Motion:** blur-in entrances and a breathing point of light. The pay processing animation (the founder's favourite) runs about 7–8.5 s inside the Pay to book panel and lands on "You're booked". Completion mirrors it, then shows the iridescent edge.
- **Screens:** request (hero photo, what happens next, photo tip), proposal (one total, business tile with credential badges, calm review state), date tiles, Apple Pay-style pay sheet, You're booked, task (scheduled / on the way with the street map / proof), your code (PIN boxes), job complete, Live Activity and Dynamic Island.
- **Locked rules:** costs and consequential actions are never hidden; the rising light shows only at commitments; the iridescent edge shows only on wins; copy says "HustleXP platform fee", never "payout"; businesses and prices are illustrative.

## Round history
| Round | What changed | Founder score |
|---|---|---|
| App-1 | First pass, charcoal band | X 7, Y 6 |
| App-2 | Enterprise polish attempt | 6 |
| App-3 | Apple / Cash App / Uber structures ("Uber clone") | — |
| App-4 | HustleXP signature layer, Manrope | 7 |
| App-5 | Pay processing moment ("best UI you've created") | — |
| App-6 | That motion language on every screen | — |
| App-7 | Night canvas, open receipt rows | 7 |
| App-8 | Custom icon set | — |
| App-9 | Three blacks texture (Martin: "too old") | — |
| App-10 | Liquid Glass | 7.5 |
| App-11 | Live Activity, 3D map, Geist Mono, reactive glass | — |
| App-12 | Weakest areas: who's coming, quote states, timeline | — |
| App-13 | Progressive disclosure | — |
| App-14 | Row polish from references | — |
| App-15 | Speckle canvas | — |
| App-16 | Reference pass on five weakest areas ("big difference") | — |
| App-17 | Second reference pass; archived | not scored |

Round logs: `10-Round-Log/app/app-1.md` … `app-17.md`. Decisions: `00-Start/Keep-Register.md`.

## Open when work resumes
- App-17 score and the speckle vs flat Night call.
- Martin's answers on maps and data (Project doc `claude/app-revamp-martin-map-and-data.md`): Mapbox, business logos and photos, live data.
- The direction doc, design-system spec and Phase 1 code were never requested (spec "Not yet"). Code would go to Martin as a branch and PR only.
