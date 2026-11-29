---
tags: [hustlexp, design, prototype, landing, review]
---
# Review A: impression review of north-star-v2/a (blind, board-anchored)

**Page:** `09-Prototypes/north-star-v2/a/index.html`, a full landing page.
**Reviewer setup:** impression reviewer. I saw only the page and the reference board, plus the E1–E8 table and its caps. I did not read any designer report or prior scores.
**Captures:** 1440×900, and 390×844 at 2x. Each first screen was captured at 0, 3, 6, 10 and 16 s, then the full page. Working files are in `/home/claude/north-star/review-a/`.

## Verdict
**Gut score: 6/10.** The rubric totals 14/16 (8.75/10), but the parity cap holds the score at **6**.

The hero and the business split are in the board's league. Next to `uber-home-ride-form` the hero is not the weakest of the four: it is the busiest, not the thinnest. Two things in the first screen still read as unfinished:
- **The logo tile is broken.** The bolt is jammed into the corner of a 66px black square.
- **The demo opens on an empty black slab.** For the first ~3 s it is just a dark box beside the photo.

Below the fold the page goes almost entirely near-black. The last three sections (the video band, the FAQ and the footer) are visibly thinner than any board shot. A stranger would not pick our hero as the weakest. They *would* pick our FAQ and footer rows as the weakest. So the parity cap does not lift.

## Gut notes, written before any measurement
- **Gut overall:** 6/10 (hero alone 6.5–7).
- **Three biggest gaps against the board:**
  1. **The hero is three competing columns:** headline, then a black chat slab, then the photo. The slab sits mostly *beside* the person (about 100px of overlap) instead of over them. At t=0 it is an empty dark box with one line of text. Airtasker floats small, bright cards over the person.
  2. **Six of seven sections below the hero sit on near-black.** The board gets its richness from bright fields: Airtasker white and blue, DoorDash red and yellow, Pinverst sunset. Violet only comes back in one bento cell and the business split.
  3. **The lower page thins out.**
     - The video band is one framed still with a Play pill and no product UI.
     - The FAQ is a bare accordion with an empty right half.
     - The footer sky is dim and short next to Pinverst's vivid panorama.
- **What is missing (not what is too loud):**
  - A working brand mark.
  - A light or colour-field section after the hero.
  - People with product UI in the lower half.
  - Real people in the services grid (it uses 3D cartoon figures).
  - A closing call to action before the footer.

## Hero next to the board (unlabeled order)
The first screen at 1440, at 16 s, is in a 2×2 grid with `uber-home-ride-form`, `airtasker-become-tasker` and `doordash-home-address-hero`, all at 1440 wide. The second screen (trust) sits below it, next to `airtasker-trust-safety`.

![[a-vs-board-hero.webp]]

## Every section next to its closest board shot (1440, same width, full resolution)
Pairs alternate sides; the FAQ has no board analogue and is shown alone.

![[a-vs-board-sections.webp]]

## Phone (390 at 2x)
The sheet shows, left to right:
1. Hero at 0 s
2. Hero at 16 s
3. Trust section
4. The "Approve the quote" bento cell
5. Business split
6. Airtasker's photo-and-cards column, at the same width
7. DoorDash Dasher photo, at the same width

![[a-vs-board-390.webp]]

At 390 the page holds up well:
- The headline and ask-pill fit the first screen.
- The quote card lands on the person by 16 s.
- The business card crossing the photo works.

The two weak spots are the same as at desktop: the broken logo tile, and the near-black run from the services grid down to the footer.

## Per-section gut scores

| # | Section | Closest board shot | Gut | Note |
|---|---|---|---|---|
| 1 | Hero: "Your to-do list, handled." | `airtasker-become-tasker` (plus `doordash-home-address-hero`, `uber-home-ride-form`) | 6.5 | Right ingredients: violet field, 106px display, person, AI demo, a quote card floating over the photo. Too crowded in three columns, empty slab at t=0, broken logo tile. |
| 2 | Trust: "Every quote reviewed" | `airtasker-trust-safety` | 6 | Same composition as Airtasker: photo on a violet block, three white chips over it, list on the right. On black instead of white, so it reads heavier and less inviting. |
| 3 | Services bento | `uber-explore-service-cards` | 5 | Richer and larger than Uber's cards. The 3D cartoon figures clash with the photo-real page. The four small cards are about 60% empty, with figures at inconsistent scale. |
| 4 | How it works bento | `pin7-webflow-agency-dark-bento` (also `flowform-studio-bento`) | 6 | Real product UI at readable size, a violet cell with a floating quote card, a photo with a status overlay. The chat cell clips its inner frame against the card edge, and the bookshelf photo ends in a hard edge mid-card. |
| 5 | "Real jobs, done by local businesses." video band | `uber-home-ride-form` (photo grid; the board has no full-bleed people band) | 4 | One framed still with a Play pill. No product, one plane, not full bleed. |
| 6 | Business split: "Run a service business on the Eastside?" | `doordash-dasher-safety-split` | 6.5 | The strongest section after the hero: violet field, a person at scale, a dark business card crossing the seam, and a white "Proposal sent" chip. |
| 7 | FAQ | none (shown alone) | 3 | A plain dark accordion. The right half of the 1440 frame is empty. |
| 8 | Footer | `pinverst-illustrated-footer-frame` | 5 | The framed-footer idea is right. The night scene is dim, short (about 330px) and low-contrast. There is no closing CTA. |

## Excellence scores (E1–E8)

| # | Check | Score | Why |
|---|---|---|---|
| E1 | Board parity | **1** | The hero is not picked as the weakest in the 4-up. The video band, FAQ and footer are visibly thinner than any board shot. |
| E2 | Hero impact | **2** | By 6 s a person has a request card, then a reviewed quote card, floating over the photo. The violet field covers 51% of the first screen and the ask-pill is the dominant action. Product UI is about 26% of the hero at its final state. Caveat: only ~14% at t=0, and the chat panel mostly sits beside the photo. |
| E3 | AI demo depth | **2** | At first-screen scale the AI asks real follow-ups ("spout or base?", "shut-off valve?"). The request card builds ("2 of 7 steps done"), then a reviewed quote arrives ($145.13). Pause is available from the start and Replay appears at the end. The three example chips swap scenarios. Clicking the panel lets the visitor type, and Send hands off to `/get-help`. |
| E4 | Richness and layering | **2** | Four sections have two or more overlapping planes: hero, trust, the how-it-works bento, and the business split. |
| E5 | Brand presence | **2** | Violet pixels cover 50.6% of the first screen and 27.2% of the first two screens (measured on the 1440 render). The page is recognisable with the logo blurred. |
| E6 | Composition variety | **2** | Seven distinct compositions: product-led hero, split photo/text, service bento, UI bento, framed video band, field/photo split, framed footer scene. |
| E7 | People and pull | **2** | People at scale with product beside or over them in four places: hero, trust, the work-in-progress cell and the business split. |
| E8 | Type scale and voice | **1** | The mechanics meet the 2 anchor: h1 106px, section heads 64–72px, marketing body 18px. The headline is category-generic, though, and not memorable on its own. |

**Total: 14/16 = 8.75/10.**
- **Caps:** no score above 6 until a blind side-by-side is judged equal. That is not met (E1 = 1), so the score is **capped at 6**. The E3 cap does not bind (E3 = 2).
- **The parity cap does not lift.**
- **Calibration note:** the rubric total sits 2.75 above the gut score. The anchors reward having the ingredients; what is missing is finish and brightness. If Sebastian's score is near 6, the anchors need tightening, as the caps rule says.

## Hygiene (pass/fail)

| Gate | Result | Evidence |
|---|---|---|
| Contrast on rendered pixels | **Pass** | Each text box's colour was checked against pixels from a text-hidden render, at 1440 (208 text nodes) and 390@2x (190), with the demo in its final state. Every visible text passes 4.5:1, or 3:1 for large text. The only flagged nodes measure 1.0:1. They are chat lines scrolled out of the demo's clip area or hidden under the quote overlay, so they are not visible. One more flag is a hidden "Replay" label; its icon is light grey on near-black. |
| 44px targets | **Pass** | Zero interactive elements under 44×44 at 1440 or 390. |
| Keyboard focus | **Pass** | 35 tab stops at 1440 and 32 at 390, in a logical order, none off-screen. Every stop has a visible ring. The hero input and demo textarea show theirs on the wrapper pill: a white 2px ring, checked on screen. |
| Reduced motion | **Pass** | With `reduce`, the demo shows its final frame at load (quote card "Selected"). There are zero running animations at 0 s and 4 s, and no video elements are created. |
| No horizontal scroll at 390/768/1024/1440 | **Pass** | `scrollWidth` equals `clientWidth` at all four widths. The chip row at 390 scrolls inside its own container. |
| Scanner (`detect.mjs`) | **Pass** | 0 findings, exit 0. The file has 16 `avoid-ai-design-ignore` notes, each with a stated reason. With them removed, a copy shows C2 (violet primary) and K2 (elevation shadow), both allowed by North Star rules 1–2. It also shows SD7, which is a false positive: a progress bar and a typing indicator. |

## Ranked changes that would raise the score most
1. **Fix the logo tile (nav and footer, every width).**
   - *Problem:* the bento class `.tile` (line 275: `padding: 32px`, border, `#110e17` background) collides with `.brand .tile`. The mark becomes a 66px black box with the 24px bolt pushed to the bottom-right.
   - *Fix:* rename the brand wrapper (for example `.brand-mark`), or reset `padding: 0; border: 0` on it.
   - *Board:* every board shot leads with a crisp mark (Airtasker, DoorDash). This is the cheapest fix with the biggest effect, because strangers read it as broken.
2. **Give the hero (1440) one composition instead of three columns.**
   - Slide the chat panel about 140px right so at least half of it sits over the photo.
   - Start the demo with the first user message already on screen at t=0, so there is no empty slab.
   - Keep the quote card's overhang.
   - Fix the half-cut first line at the top of the chat scroll in the final frame.
   - *Board:* `airtasker-become-tasker`, where compact cards sit on the person, not beside them.
3. **Put one bright field after the hero.** Move the trust section (1440 and 390) onto white or pale lilac with violet accents. Right now everything from y=896 to the end is near-black except two violet blocks.
   - *Board:* `airtasker-trust-safety` (white) and `doordash-dasher-safety-split` (yellow field).
4. **Turn the video band (1440 and 390) into a full-bleed people band with product on it.**
   - Make it full bleed, or a 2–3 clip grid.
   - Float one product state over the pressure-wash clip, such as "Proof ready for review" or a reviewed-quote chip.
   - *Board:* `uber-home-ride-form` photo grid for the people, `doordash-dasher-safety-split` for scale.
5. **Make the footer scene vivid and add a closing CTA (1440 and 390).**
   - Grow the scene to about 45% of the frame.
   - Push it to dusk: a lilac-to-violet horizon glow instead of a dim grey-violet sky.
   - Set the frame on a coloured backdrop.
   - Add the ask-pill ("Describe your task") into the scene.
   - *Board:* `pinverst-illustrated-footer-frame`.
6. **Give the FAQ (1440) a second plane.** Use a two-column layout: heading, the ask-pill and a person-with-answer card on the left, questions on the right. Or put a photo-plus-chip in the empty right half.
   - *Board:* the text-beside-image balance of `airtasker-trust-safety`.
7. **Rewrite the headline (E8 → 2).** "Your to-do list, handled." could belong to any task app. Write a line only HustleXP can say, built on the reviewed-quote promise, and keep the 106px setting.
8. **Fix the services bento (1440 and 390).**
   - Size the figures consistently. In the four small cards they fill about 35% of the height and float in empty space; anchor them to the bottom-right at a common scale, as `uber-explore-service-cards` does with its objects.
   - Better: replace them with real-moment photos, so the grid matches the photo-real hero, trust and business sections.
9. **Clean up crops in the how-it-works bento.**
   - At 1440 the chat cell clips its inner frame on the right and bottom edges.
   - At 1440 the bookshelf photo ends in a hard vertical edge mid-card.
   - At 390 the step labels in "Proof ready for review" run past the card's padding.

Related: [[North Star Mode]]
