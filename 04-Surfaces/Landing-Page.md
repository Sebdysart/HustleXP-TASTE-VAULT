---
tags: [hustlexp, design, surfaces, landing]
---
# Landing Page

The plan for the home page revamp (Sebastian, 2026-11-23). **Goal:** more visitors start a request and finish intake. Intake completion is the number to watch. **Bar:** it can sit next to Uber, DoorDash and Moov and still look like HustleXP: dark, violet, the bolt.

Builders work from four things:
- this note (structure);
- [[Landing Copy Deck]] (words);
- [[Layout and Spacing]] (rhythm);
- [[Quality Scorecard]] (the bar).

Once it exists, the target picture is the reference for everything ([[Landing North Star]]).

## Sections, top to bottom  [decided 2026-11-23, order may change]
| # | Section | Job | Built from |
|---|---|---|---|
| 1 | **Hero** | One-colour headline, one promise, one primary button ("Describe your task" → /get-help), the service area | Approved hero photos ([[Approved Assets]]: cleaner, painter), [[Landing Copy Deck]] → Hero |
| 2 | **Trust line** | Three short, provable promises, directly under the hero | Copy deck → Trust line; flat, no icons unless functional |
| 3 | **Services** | What people can ask for; each item starts a pre-filled request | Existing service browser + 3D characters ([[Cards and Tiles]]) |
| 4 | **How it works** | Three steps, each illustrated with a **real product state built in code**, not an icon or a screenshot | [[Product States]] (from /demo); secondary action "Try the demo" → /demo |
| 5 | **The work** | The 15s montage, wide, with no claim beside it | `footer-montage-v6` ([[Approved Assets]] → Footer) |
| 6 | **For businesses** | A quiet band for providers → register | Copy deck → For businesses; secondary button |
| 7 | **FAQ** | Short, plain answers that match the real flow | Copy deck → FAQ |
| 8 | **Footer** | The framed card with the night-sky strip ([[Footer Scene]]) | Night-sky clip, Pinverst structure |

## Rhythm map  [proposed 2026-11-24]
How the page breathes, top to bottom. Every section has one job, one kind of content and one beat. Two loud beats never sit next to each other, and two text-only sections never touch. The bolt parts and the light come from [[Brand from the Mark]].

| # | Section | Bolt part | Beat | Content | Density | Light | Phone |
|---|---|---|---|---|---|---|---|
| 1 | Hero | Top blade | **Loud** (the defining moment) | Photo + live UI (composer) | Low: headline, one line, composer | Dusk (blue-hour photo) | Headline, composer and area line on the first screen; photo cropped to the subject, no dead band |
| 2 | Trust strip | Top blade | Quiet | Text: three promises, no icons | Very low | Dusk edge | Stacks to three short rows; no carousel |
| 3 | Services | Top blade | Medium | 3D characters (tiles) + chips | Medium | Neutral | 3×2 tiles, then chips that wrap |
| 4 | How it works | **Crossbar** | Medium, calm, centred | Real product states (UI) | High but ordered | Neutral, the quote card is the pivot | One step at a time, each with its state |
| 5 | The work | Bottom blade | **Loud** (cinematic, no UI) | Video montage in a frame | Very low: one heading | Overcast day, one shared grade | 16:9 crop, pause control |
| 6 | For businesses | Bottom blade | Quiet | Text + one secondary action | Low | Neutral | Full-width secondary button |
| 7 | FAQ | Bottom blade | Quiet | Text | Medium | Neutral | Full-width rows |
| 8 | Footer | Close | Medium, cinematic close | Night-sky strip in a framed card + links | Low | Night (the mark's deep violet) | Strip 16:9 or 3:1 crop, links in two columns |

Loud beats: 1 and 5, separated by three quieter sections. Content alternates photo/UI → text → characters → UI → video → text → text → video. The FAQ and For businesses are both text; keep For businesses visually lighter (one line, one button) so they don't read as one block.

## The defining moment: three candidates (round 0)
- **A. The strike:** the hero composer is live. As the example request types in (or the visitor types), the structured request card fills in beside it on desktop and under it on phones. The product working in the first five seconds. Lit-means-active: the card's edge turns lavender when it's ready.
- **B. Clear price:** the hero pairs the composer with a quote card showing its price breakdown (Quote before tax, HustleXP platform fee): Wise-style proof at the top of the page. The crossbar moves up into the hero.
- **C. The work:** a photo- or video-led hero (Uber, Thumbtack) with the composer laid over the image; the product appears from section 4 on.

## Page rules
- **Brand from the mark.** Colour roles, lit-means-active, one light direction, dusk to night ([[Brand from the Mark]]). No bolt shapes or diagonals.
- **One primary (violet) button per screen.** Everything else is secondary or a text link.
- **One loud moment per page:** the hero. The montage is the only other motion besides feedback ([[Motion]]).
- **Sentence case.** No eyebrows, glow, glass or gradient fills ([[DESIGN]], [[AI Slop Tells]]).
- **Mobile at 390 first.** The hero's primary button and the service area are visible on the first screen.
- **Every claim comes from the copy deck's claims ledger.** No numbers, ratings or counts we can't back.
- **Generated people:** no names, quotes, ratings or captions that present them as real HustleXP providers or customers.

## Open decisions
- **The violet smoke background (Martin's).** It runs behind the FAQ and stops dead above the footer (the seam on PR #33). Proposal: keep it behind the hero only, or fade its bottom. Martin to decide.
- **Service area wording [decided 2026-11-24].** "Serving the Eastside: Redmond, Bellevue, Kirkland, Sammamish and Issaquah." replaces both `copy.ts` ("Seattle, Bellevue, Redmond, Sammamish") and the footer line.
- **The montage section.** Keep it, or drop it if the page feels long once built. Decide on the north-star picture.
- **Hero photo placement.** Full-bleed behind the copy (today) or framed on the right like Uber. North-star call.
- **How it works: static or interactive.** Three cards, or the accordion that swaps the product state ([[Landing Kit]] has both). North-star call.
- **Service tiles vs chips [decided 2026-11-24].** Six services with a 3D character get tiles (moving, cleaning, lawn, assembly, painting, drywall); the other six are chips. Keeps one object per tile and a clear two-level hierarchy; a character for every service would make twelve equal tiles and a long phone scroll.
- **Pre-filled requests.** No route starts a request with a service filled in; the kit uses `/get-help?service=` as a stand-in. Should hero composer text also carry over to /get-help? Martin.
- **Footer [decided 2026-11-24].** Label "Register your business"; "Start earning" is dropped; Privacy and Terms move to the legal row; "Built for real work in real places." goes. PR #33 still says "Register a service business" and needs the same changes.
- **Demo proof photo [decided 2026-11-24].** Generated; approved for the how-it-works proof state ([[Approved Assets]]).
- **Phone section spacing.** The reconciled rules halve today's phone gaps between sections. Judge it on the north-star page.
- **Stale copy blocks in `copy.ts`** (`stats` "pilot targets", the founder `testimonials` naming TaskRabbit, the `tiers` XP unlocks) describe the old gig model. Keep them off the landing page; Martin to decide whether to delete them.

## How it gets built
1. **Inputs ready** (vault gaps below).
2. **North star:** one session designs the full page as a static HTML/CSS page at 390 and 1440, from these notes, the real assets and the product states. Iterate it against [[Quality Scorecard]] until it scores 8.5 or more. Sebastian approves.
3. **Build:** one session per two or three sections, on a branch from `dev`, matching the approved north star with the screenshot harness. avoid-ai-design plus the scorecard on every pass. Martin reviews and merges.
4. **Measure:** intake starts and completions before and after.

## Vault inputs for the best possible page
| Input | Status |
|---|---|
| [[Landing Copy Deck]] | Claims confirmed 2026-11-24, except the montage heading (on hold: the clips are generated) |
| [[Layout and Spacing]] | Checked against the code 2026-11-24 (see Code reconciliation). Phone section gaps are now half of today's: eyeball on the north star |
| [[Quality Scorecard]] | Calibrated 2026-11-24 with image anchors for every 0/1/2. Current site scores 2.7/10 |
| [[Product States]] (real UI from /demo) | Captured 2026-11-23: 24 states, old styling |
| [[Product States v3]] | Rebuilt 2026-11-24: intake, quote, scheduled, proof → completed, 8.6–9.5. Landing crops ready. Bug table for Martin |
| [[Landing References]] (2–4 per section, phone and desktop) | Filed and annotated 2026-11-23: 68 shots across 8 sections. Gaps: a trust-line strip, more media bands |
| Motion references | Filed 2026-11-23: 5 clips in [[Landing References]] → Motion. Timing must be measured live, not taken from the clips |
| [[Landing Kit]] | Built 2026-11-24: 8 components with every state, 9.1–10; how it works uses the v3 crops. Proposed token values are in `tokens.css` (`--hx-v3-*`) |
| Footer night-sky strip | Cleaned 2026-11-24: 4:1, 10 s loop ([[Approved Assets]] → night-sky strip) |
| [[Landing North Star]] | Round 3 recommended for approval 2026-11-24 (22/22); waiting on Sebastian |

Related: [[Customer Surfaces]] · [[Reference Board]] · [[Landing References]] · [[Upgrade Plan]]
