---
tags: [hustlexp, design, prototype, landing, review]
---
# Review B: impression review against the board

Page: `09-Prototypes/north-star-v2/b/index.html`. Reviewed 2026-11-24. I read the board, this page, and the E1–E8 table and its caps in [[North-Star-Mode]]. I did not read the designer report, earlier reviews, or other notes.
Captures: 1440×900 and 390×844 @2x at 0/3/6/10/16 s, full pages, plus 768, 1024, 1180 and 1280 checks. Working files are in `/home/claude/north-star/review-b/`. The blind key is `blind/KEY.json` and the full-resolution pairs are in `pairs/`.

**Verdict: 6/10, capped. The parity cap stays on.** My gut score is 6.5. The rubric gives 15/16 (9.4/10), and that gap is the main finding. The page has every ingredient the scorecard asks for. Next to the board it still looks a notch thinner: the photography is flatter, the footer scene is weaker, the middle of the page is one long black run, and the how-it-works bento breaks between 1024 and 1280 px.

## Gut, written before measuring
**6.5/10.** Three biggest gaps against the board:
1. **The photos have less life.** The hero shows a muted man looking down at a counter. The board heroes are warm, saturated, smiling and in motion: the Airtasker painter, the DoorDash Dasher at blue hour. Our photos look like flat, overcast stills, especially in the people band and the FAQ walk-up.
2. **The middle is one long near-black run.** Services, how it works, real jobs and FAQ are all dark, and only the business band breaks the run. The board alternates loud colour fields with white or yellow (Airtasker blue then white, DoorDash red then yellow). After the lavender band there is no light, warm moment.
3. **The hero copy column is busy.** It stacks seven things: headline, subhead, input, "Or try" label, chips, location line and a disclaimer. The board heroes stack three or four. The how-it-works bento is about 2,050 px of small UI text at 1440.

What is missing (not what is too loud):
- **A brand drawing layer.** Airtasker draws in blue over its photos. Our product cards do the overlay job, but nothing is drawn.
- **Anything standing in for scale or rating proof.** That is fine pre-launch, but the space is simply empty.
- **A third trust point.** Airtasker's trust section has three items with links. Ours has two.
- **Mobile finish.** The chip row clips ("Clean b"), the footer placeholder clips ("needs dc"), and the small service cards drop their "Get a quote" pill.

## Section by section (ours left, closest board shot right, same width)
![[b-vs-board-sections.webp]]

| Section | Closest board shot | Gut | Note |
|---|---|---|---|
| Hero 1440 | airtasker-become-tasker | 7.5 | Right recipe: violet field, a person, three floating product states, the action dominant. The person is passive and the copy column is crowded. |
| Hero 390 | airtasker-become-tasker | 7 | Violet field, face, then the demo card. The quote arrives just below the fold. Chips clip. |
| Every quote reviewed (lavender) | airtasker-trust-safety | 6.5 | Good layering (photo, violet block, three chips). Two points instead of three, plain type, about 150 px of dead space below. |
| What can we help you with | uber-explore-service-cards | 6.5 | Richer than Uber's cards. The 3D mascots read as generic generated characters. Small cards on 390 lose their CTA. |
| How it works (bento) | pin7-webflow-agency-dark-bento | 6 at 1440, 4 at 1024–1280 | Real UI at real size, and the quote card is the hero of the section. Dense, and it collides at laptop widths (below). |
| Real jobs (people band) | uber-home-ride-form photo grid | 6 | Full-bleed and big, but the light is overcast grey and about 130 px of black sits below the grid. The heading says "Real jobs" over what look like generated stills. |
| Run a service business | doordash-dasher-safety-split | 7.5 | Strongest section. Split field and photo, the business quote card overlapping the seam, a chip. |
| FAQ | airtasker-trust-safety | 6 | Competent. It repeats the trust band's composition, and the card's shadow reads as a smudge on near-black. |
| Footer | pinverst-illustrated-footer-frame | 5.5 | The frame is right but the scene is thin: mostly gradient sky over a small ridge silhouette. On 390 it is long and dark below the scene. |

## Blind parity test
![[b-vs-board-hero.webp]]

I made an unlabeled 4-up for each section with three board shots in shuffled order. Caveat: I made the shuffle, so I was not truly blind. I judged on composition and richness, not on order.

| Set | Would a stranger pick ours as weakest? |
|---|---|
| First screen (vs Airtasker hero, DoorDash hero, Uber ride form) | **No, narrowly.** The Uber shot reads plainer. I am about 65% confident. Against Airtasker and DoorDash alone, ours loses on photo warmth. |
| Trust band (vs Airtasker trust, DoorDash split, Airtasker hero) | **Yes, narrowly.** All three references are strong colour or illustration pieces, and ours is the plainest. |
| Services (vs Uber cards, pin7, Flowform) | No. Uber's is plainer. |
| How it works at 1440 (vs Uber cards, Flowform, pin7) | No at 1440. **Yes at 1024–1280**, where cards cover the price and the CTA. |
| People band (vs Flowform, Uber, DoorDash split) | No, narrowly. |
| Business band (vs Airtasker ×2, DoorDash split) | No. |
| FAQ (vs Airtasker trust, pin7, Uber) | No, narrowly. |
| Footer (vs Flowform, DoorDash hero, Pinverst) | **Yes.** Pinverst's painted scene is far richer. |

Six of eight sets hold at 1440, but several of those passes lean on Uber's deliberately sparse shots. **The parity cap does not lift.** I cannot say with confidence that a stranger would not pick ours. The footer and trust band lose their sets, and how-it-works breaks at common laptop widths.

## E1–E8
| # | Score | Why |
|---|---|---|
| E1 Board parity | 1 | The hero holds its 4-up narrowly. The footer, the trust band and how-it-works at 1024–1280 are visibly thinner. |
| E2 Hero impact | 2 | A person with a chat panel, then the request card, then the reviewed quote floating over the photo; a violet field; the input dominant. |
| E3 AI demo depth | 2 | First-screen scale. The AI asks a real follow-up, the request card builds over 7 steps, and a reviewed quote arrives. Pause, then Replay. Typing in the composer hands off to the real intake (checked). |
| E4 Richness and layering | 2 | Hero, trust band, how it works, people band, business band, FAQ and footer each have two or more overlapping planes. |
| E5 Brand presence | 2 | Violet owns the whole first screen; lavender fills the second. |
| E6 Composition variety | 2 | Seven distinct compositions. Trust and FAQ share one. |
| E7 People and pull | 2 | People at scale in six places, each with a product state (see the truth-gate note below). |
| E8 Type scale and voice | 2 | h1 106 px, section heads 64–72 px, body 18–20 px. "Your to-do list, handled." stands on its own. |

**Raw 15/16 = 9.4/10. The parity cap holds, so the score is 6/10.** The E3 cap does not apply. The rubric and my gut differ by about 3 points. This page satisfies the rubric's letter, so the anchors probably need recalibrating against Sebastian's score.

## Hygiene (pass/fail)
| Check | Result |
|---|---|
| Contrast on rendered pixels | **1440 pass** (242 text runs) and **390 pass** (193). The only flags were screen-reader-only labels and chat lines scrolled out of the panel. **768 fail:** the 14 px hero disclaimer sits over the photo's hands at 2.76:1 (5th percentile; median 6.2). |
| 44 px targets | **Pass.** No target under 44 px at 1440 or 390. |
| Keyboard focus | **Pass.** Every stop shows a 2–3 px ring, including the pill input. The order is logical: nav, ask, chips, pause, composer, sections, FAQ, footer. |
| Reduced motion | **Pass.** The final frame (reviewed quote) shows at 0 s, with no running animations and no video. |
| No horizontal scroll at 390/768/1024/1440 | **Pass.** scrollWidth equals clientWidth at all four. The chip row scrolls inside itself. |
| `detect.mjs` | **Pass.** 0 findings. |
| Extra: breakpoints | **Fail.** At 1024, 1180 and 1280, the "Behind the scenes" card covers the "$" and the business name on the $96.75 quote. At 1024 it covers most of the price, and "Payment complete" covers "Choose Demo Assembly Co." The request tile's text overflows its card at 1024. The proof card cuts the "Follow it to done" body at 1024 and 1280. At 768 the hero photo sits under the violet gradient, so the face is hidden, and it hangs about 84 px into the lavender band. |
| Extra: truth gate | **Risk.** "Real jobs, done by local businesses." sits over photos that look generated (footer-montage stills). The banned list rules out generated people presented as real providers. Also confirm that "Every business on HustleXP shows proof of insurance" is true today. |

![[b-vs-board-390.webp]]
*Top: 390 first screen at 0 s and 16 s, the hero demo, and the three board heroes at the same width. Bottom: the 768 hero and the 1024 how-it-works collisions.*

## Ranked changes that would raise the score most
1. **Fix the how-it-works bento from 1024 to 1320 px.** Below 1320, dock "Behind the scenes" above the quote card or off to the left of it so it never covers the price or the business name. Dock "Payment complete" under the CTA, not on it. Let the request tile grow in height. Below 1280, stack "Follow it to done" as text first, then the photo with the proof card. Board: pin7, where each overlay stays inside its tile. This fixes a visible break on the most common laptop widths.
2. **Rebuild the footer scene to Pinverst richness (1440 and 390).** Use layered Eastside ridgelines, Lake Washington with the dusk reflected, a few warm porch or window lights, and the scene at about 60% of the frame height. On 390, put the link columns in a two-column grid, cut the dark run, and shorten the placeholder so it does not clip. Board: pinverst-illustrated-footer-frame.
3. **Warm up and wake up the photography.** Swap the hero photo for someone engaged in a real moment (reacting to the quote, warm light). Grade the people band to blue hour with warm interior light instead of overcast grey. Boards: airtasker-become-tasker, doordash-dasher-safety-split.
4. **Break the black run.** Turn services or the FAQ into a light (white or lavender) section, so the page alternates violet, light, dark, violet, light, dark. Boards: Airtasker blue then white, DoorDash red then yellow.
5. **Finish the trust band (1440).** Add a third point (for example "Pay only after you approve"), cut the dead space at the bottom, and add one brand drawing over the photo edge, such as a lavender bolt-structure outline (not sparkles). Board: airtasker-trust-safety.
6. **Fix the 768 hero.** Anchor `m-photo` below the chips the way 390 does, or switch to the split layout from 900 px. Clip the photo to the field and move the disclaimer off the photo. This also fixes the 768 contrast failure.
7. **Make the people band truthful and tighter.** Retitle it if the photos are generated (for example "What a job looks like on HustleXP"), cut the 130 px of dead black, and add a product state to the truck photo.
8. **Thin the hero copy column (1440).** Move the disclaimer into a caption under the photo, and fold the location line into a small "Eastside, WA" chip above the headline. Board: uber-home-ride-form, "Seattle, US · Change city".
9. **Mobile polish (390).** Add an edge fade to the chip row, and keep "Get a quote" on every service card. Board: uber-explore-service-cards, where every card keeps "Details".
