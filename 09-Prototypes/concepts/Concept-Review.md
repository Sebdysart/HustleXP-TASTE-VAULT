---
tags: [hustlexp, design, prototype, landing, review]
---

# Concept review: V, D and P against the board

This review was blind and anchored only on the board. The bar is airtasker-become-tasker, doordash-home-address-hero and uber-home-ride-form, with the rest of `05-References/external/` for context. I captured each concept at 1440×900 and 390×844 (2x), at 0, 3, 6, 10 and 16 s, plus full page. I also checked the "take over" path: you click the chat box, type, and press Enter. The working captures are in `/home/claude/north-star/review-concepts/`.

**Pick: V (violet field) as the base, with two parts taken from D and one from P.** Details are under "Pick" below.

## Gut scores (written before measuring)

| | Gut /10 | Three biggest gaps vs the board | What's missing |
|---|---|---|---|
| **V**, violet field | **5.5** | 1. The right side of the hero is a large dark app window (388×590) that is bigger than the visible person. Airtasker uses one photo and three small white cards. 2. The first screen at 390 has no CTA button. At the end of the animation the quote card stacks over a clipped chat: "Repair a dripping kitchen faucet" shows half-cut behind it. 3. At 1440 the quote card hangs about 90px past the hero, and then there are about 150px of empty black before section 2. | An action in the hero that looks like an action. DoorDash and Uber put the input field in the hero. Ours has one, but it looks like part of the animation. |
| **D**, dusk stage | **4.5** | 1. It is night-graded and mostly black. The board is daylight and saturated, so this reads as a dark-mode SaaS page. 2. At 1440 the hero has no primary CTA in its body. There is only the nav pill and a 13px "Try the demo" link under a vertical stack of five chips. 3. Three columns compete for attention (copy and chips, chat, progress plus quote plus toast over the photo), and there's nowhere for the eye to rest. | Warmth and daylight. Its **business split section** is the best section across all three concepts (purple field, real UI card, a workshop photo of a man at full height), and V and P don't have one. |
| **P**, product-led | **4.5** | 1. A centred headline over a big app window is the Linear/Vercel SaaS frame, not consumer local services. The dark top with a violet band reads as arbitrary. 2. At 1440 there is no hero CTA except the nav. The example chips are below the fold. 3. At 390 the page is 5,164 CSS px (10,328 device px) for a hero and one section. The bento stacks into a wall of small UI. | People and place. There is one person on the whole page. The bento is the most complete how-it-works of the three, but its card text is 12–13px and only one tile has a photo. |

## Side-by-side with the board (blind sheets)

![[concepts-vs-board-1440.webp]]

![[concepts-vs-board-390.webp]]

*(The tile order was deliberately mixed. Key for the 1440 sheet, row by row: Uber / V, DoorDash / P, Airtasker / D. Key for the 390 sheet, left to right: D, board column, P, V.)*

**Would a stranger pick ours as the weakest?** Yes, for P, which is the first one picked: dark, centred, full of UI, template-looking. D is next, because it's the darkest tile on the sheet next to DoorDash red and Airtasker blue. V is the only concept that holds its own on colour and attitude. It still looks busier than all three board shots: four dark panels against Airtasker's three small white cards. At 390, V and P are nearly the same picture. D's photo-behind-headline is the only 390 first screen that looks like a consumer brand. **None of the three passes the parity test, so the cap of 6 applies.**

## Excellence Scorecard (measured after the gut scores)

Measurements:
- **H1 size:** V 106/44px (1440/390), D 112/60, P 104/46.
- **Section heads:** V's three statements about 64px, D 72, P 64.
- **Body text:** median 14–15px in all three. None reaches 18px.
- **Violet share of the first two screens (1440 / 390):** V 29% / 39%, D 18% / 20% (mostly the business section and the graded photo), P 28% / 21%.
- **Take-over:** works in all three. Click the chat box, type, Enter, and it submits to `/get-help` with the text.

| | V | D | P |
|---|---|---|---|
| E1 Board parity | 1 | 1 | 0 |
| E2 Hero impact | 2 | 1 (no hero CTA) | 1 (UI dominates, photo pushed aside) |
| E3 AI demo depth | 2 | 2 | 2 |
| E4 Richness and layering | 1 (hero and section 2 only) | 1 | 1 |
| E5 Brand presence | 2 | 2 (just passes, as graded photo) | 2 |
| E6 Composition variety | 1 | 1 | 1 |
| E7 People and pull | 1 (2 places) | 1 (2 places) | 1 (1 place) |
| E8 Type scale and voice | 1 (390 H1 44px, body 15) | 1 (body 14–15) | 1 |
| **Total /16** | **11** | **10** | **9** |
| Scaled /10 | 6.9 | 6.3 | 5.6 |
| **After caps** (parity not judged equal, so max 6) | **6.0** | **6.0** | **5.6** |

**Calibration flag:** for D, the rubric score (6.3) and my gut score (4.5) differ by more than 1.5. The rubric over-credits D. E3 is shared demo code, so all three concepts get the 2. E5 passes on the letter through a purple-graded night photo and the second section, but a 200px thumbnail of D's hero reads as black. My ranking holds whichever number you use: **V > D > P**. The four checks that hold all three back are E4, E6 and E7, because a hero plus one section can't reach those anchors, and E8, because body text is 14–15px instead of 18px.

## Pick

**Use V as the base.** It is the only hero that puts a brand colour field, a big white headline and a white pill CTA together the way airtasker-become-tasker does.

Take these parts from the other concepts:
- **From D, the 390 hero treatment:** a full-bleed photo behind the headline, with the chat card overlapping the lower third and the nav "Describe your task" pill kept visible. Also D's 60px mobile H1.
- **From D, the business section ("Run a service business on the Eastside?") as is:** the purple field and copy on the left, the opportunity card bridging into the workshop photo, and the "Proposal sent" chip. It is the closest thing to doordash-dasher-safety-split in any concept.
- **From P, the "How it works" bento as the structure of the how-it-works section:** one wide violet tile for the quote card, plus tiles for request, pay and proof. It needs the fixes in change 6 below.

Don't use D's night grade or desktop three-column hero, or P's centred headline and dark/violet band hero.

## Ranked changes for V (highest score lift first)

1. **Hero, 1440: calm the right side (E1, E2).** Shrink the chat panel from 388 to about 340px wide and about 480px tall. Give the photo more width (about 560px) and keep the face uncovered. Show **one** floating state at a time beside the chat: progress, then the quote card, then "reviewed". Don't show all three plus a toast at once. Make the floating state cards **white with dark text**, like the $179 and $2,786 cards in airtasker-become-tasker. Dark cards on violet read as black blobs at thumbnail size. This one change does the most for the "would a stranger pick it as weakest" test.
2. **Hero, both widths: make the input look like the action (E2, E3).** The take-over already works, but nobody will know it's there. Put a white input pill (56px tall, arrow button, the placeholder "For example: assemble a dresser…") in the left column in place of the white "Describe your task" button. Wire it to the same take-over and submit to `/get-help`. doordash-home-address-hero and uber-home-ride-form show how: the hero *is* the form. At 390, put it right under the subhead so the first screen has an action. Today the only action on V's 390 first screen is the chat box at the fold, and it looks like a recording.
3. **Hero, 390: take D's layout and stop the end-state pile-up (E1, E7, E8).** Use a full-bleed photo under a 56–60px H1 (now 44px), with the chat card overlapping the lower third. In the chat, swap states with a crossfade instead of stacking the quote card over a half-visible request card. At t16 the clipped "Repair a dripping kitchen faucet" line and the "Continue to details" button bleed out from under it. "Demo Plumbing Co." also wraps to two lines at 390, so shorten it or drop the avatar.
4. **Hero, 1440: clear clutter under the CTA, and fix the bottom edge.** Cut the five chips to three in one row. Fold the "Serving the Eastside…" line into the subhead or move it to the nav as a location chip, the way Uber shows "Seattle, US · Change city". Either cut the 90px overhang of the quote card past the violet field, or make it a deliberate bridge and start section 2 content right under it. Today there are about 150px of empty black.
5. **Section 2 (the trust split), 1440: one display moment, not three (E8).** The three 64px heads stacked compete with each other. Keep "Every quote reviewed" as the 64–72px head, because it's the differentiator. Turn "See the price first" and "Insured businesses" into 24px titles with 18px body and a small icon, like the list in airtasker-trust-safety. Raise body from 15 to 18px across the page. Remove the empty black band (about 200px) below the section.
6. **Full page: add the borrowed sections, then a footer scene (E4, E6, E7).** Order: hero → trust split (V) → how-it-works bento (P) → business split (D) → framed footer scene (pinverst-illustrated-footer-frame). In the bento, put a real photo in at least two tiles (flowform-studio-bento mixes photo tiles with text tiles), set card text to at least 15px, and keep the violet quote tile. That gives five distinct compositions and layering in four or more sections.
7. **People in more places (E7).** The page needs a person in a real moment with the product in at least three sections. V's hero homeowner and the contractor-with-homeowner shot already exist. Add D's business owner with his phone, and a homeowner looking at the proof photo in the bento's "Follow it to done" tile.
8. **Small demo bugs to fix before scaling up.** In both V and D, the progress panel runs ahead of the chat. At 3 s it shows "2 of 7 steps done", with "Work understood" ticked, while the chat still says "Reading your message" after the first message. Tick "Work understood" only once the follow-up question appears. In V at 10 s, the panel title still says "New request" while "Understood so far" is already filled in, so update the title when the summary appears.
