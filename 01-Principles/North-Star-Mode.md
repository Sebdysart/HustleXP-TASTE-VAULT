---
tags: [hustlexp, design, principles, landing]
---
# North Star Mode

**For the landing page (and any marketing page), these rules and this scorecard override the stricter v3 upgrade rules.** Adopted 2026-11-24, after Sebastian rated the round 3 north star 4/10 ("not even close to the reference board") while our own scorecard gave it 22/22. Three red teams found why: the [[Reference Board]] was never used as the bar, the scorecard rewarded removing things, and the anti-slop rules removed expression along with the tells. Plan: project doc `claude/landing-redteam-plan-2026-11-24.md`.

The bar is the **reference board** (`05-References/external/`): Airtasker become-a-tasker and trust-and-safety, DoorDash hero and Dasher split, Uber ride form and service cards, Flowform bento, dark Webflow bento, Pinverst footer. Read them for **richness**, not only structure: their layers, colour share, type scale, people and product UI fidelity are the target.

## What's allowed now
1. **Violet as a field colour.** One or two flat violet sections or blocks per page (the role Airtasker's blue and DoorDash's red play). Still only one solid violet *button* per screen; on a violet field the primary is white with violet text.
2. **Depth and layering.** Opaque product cards float over photos and overlap section edges, with a dark elevation shadow (`0 24px 48px -12px rgba(0,0,0,.55), 0 2px 6px rgba(0,0,0,.35)`), at deliberate 24/32/48px offsets.
3. **One scripted product sequence.** The AI intake demo plays once on load, with pause from the start and replay; reduced motion shows the final frame. This is Home's hero moment ([[Motion]]'s typing-demo ban doesn't apply to it).
4. **Type scale.** A display role 88–112px for one or two moments; section heads 56–72px with an optional muted second line; marketing body 18px.
5. **Product UI at real size.** Readable without zooming, real strings and states from the product, the quote card the largest product surface. No 334px crops with 12px text.
6. **Composition variety.** No two sections share a composition.
7. **People at scale** in three or more places, each in a real moment with product UI beside or over them.

[[Brand from the Mark]] still holds (colour roles, upper-left light, dusk to night, the bolt structure, lavender = lit/active), with rule 1 and 2 above widening what the faces of the crystal may cover.

## Still banned (real tells)
Gradient fills on buttons, cards or text; glows and blurred blobs; glass; sparkles and decorative AI icons; caps eyebrows; accented headline words; arrows glued to labels; ambient loops (muted videos that pause offscreen excepted); invented numbers, ratings, reviews, testimonials or press logos; generated people named or presented as real providers or customers; emoji as UI.

## Excellence Scorecard (replaces the 11-check score for the landing page)
**Hygiene gates, pass/fail, worth no points:** the old [[Quality Scorecard]] checks for truthful copy (#6), approved imagery (#7), accessibility (#9), phone first screen (#10), scanner (#5), token fidelity (#4, up to three listed deviations) and one violet *button* per screen (#3). A hygiene fix may never lower an excellence score.

**Excellence, 8 checks, 0/1/2, scored from full-resolution side-by-sides at 1440 and 390 against the named board shots (no thumbnails):**

| # | Check | 0 | 1 | 2 |
|---|---|---|---|---|
| E1 | Board parity | Instantly picked as the weaker, "template" one next to `airtasker-become-tasker` | Same league in some sections, visibly thinner in others | Mixed unlabeled with `airtasker-become-tasker`, `doordash-home-address-hero`, `uber-home-ride-form`, ours isn't picked as weakest |
| E2 | Hero impact | Photo in a frame, text column, one small card (round 3) | Photo and product UI side by side, not composed; UI under 25% of the hero | A person with 2–3 real product states floating over the photo, brand colour present, the action dominant (Airtasker) |
| E3 | AI demo depth | Static crops, or a placeholder typing into a box (round 3) | A scripted multi-turn conversation, but small or below the fold | First-screen scale: the AI asks a real follow-up, the request card builds, a reviewed quote arrives; the visitor can take over; replayable |
| E4 | Richness and layering | One plane per section | Layering in the hero only | Four or more sections with two or more overlapping planes (photo, floating UI, chip, colour field) |
| E5 | Brand presence | At a 200px thumbnail the brand is one button and a 1px edge | Violet owns one section | Recognisable with the logo blurred: violet owns at least 15% of the first two screens as fields, light or graded photography |
| E6 | Composition variety | Every section is a heading plus equal dark cards | 2–3 distinct compositions | 5 or more distinct compositions (split photo/field, bento of real UI, full-bleed people band, product-led hero, framed footer scene) |
| E7 | People and pull | One cropped photo, a montage at thumbnail scale | People at scale in one place | People at scale in 3+ places, each in a real moment with the product |
| E8 | Type scale and voice | Max 64px, most text 13–16px | One display moment | Display 88px+ on 1–2 moments, section heads up to 72px, 18px body; the headline memorable on its own |

Total /16, scaled to /10. **Caps:** no score above 6 until a blind, full-resolution side-by-side with the board is judged equal; no score above 5 unless E3 is 2; Sebastian's score is the record, and if the rubric differs from it by more than 1.5 the anchors are recalibrated. **Ship bar:** 8/10, all gates pass, parity cap lifted, Sebastian 8 or more. Round 3 on this scorecard: 1/16.

## Workflow
1. Demo first: the AI intake demo is built and judged alone (E3).
2. Explore hero concepts from scratch (no kit), each with the demo, a person and a violet field; blind side-by-side with the board.
3. Build the page section by section, each with its own board target.
4. Two reviewers that never mix: an **impression reviewer** (sees only the page and the board, no rules, no prior scores; writes a gut score and the three biggest gaps before measuring) and a **hygiene auditor** (pass/fail).
5. Sebastian scores every round. Blind tests from round 1. The kit is extracted after approval.

Related: [[Landing Page]] · [[Reference Board]] · [[Quality Scorecard]] · [[Brand from the Mark]] · [[Landing North Star]]
