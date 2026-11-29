# Impression review: north-star-v2/e (blind, board-anchored)

Page: `/home/claude/vault-new/09-Prototypes/north-star-v2/e/index.html`, served through Playwright request routing (`vault_route.py`). There were no console errors.
Captures: 1440×900 and 390×844 @2x. First screen at 0, 3, 6, 10 and 16 s, plus full page after a scroll-through. Sheets are in `impression-shots/`. The key to the unlabeled tile order is `impression-shots/sheet-key.json`.
I did not read any designer report or vault note. As instructed, the E1–E8 table is replaced by per-section gut scores.

---

## 1. Gut read (written before measuring anything)

**Gut score: 6.0 / 10 against the board.**

This is competent and coherent. It is a good dark product page. Next to the board, though, it reads as an AI/SaaS product page and not as a consumer local-services brand. Airtasker and DoorDash give you an emotion in half a second: a saturated brand field, a happy person, playful brand marks drawn over the photo. Ours gives you a dark interface. The hero holds up against Uber, which is also dark and spare. Against Airtasker and DoorDash it is the least joyful of the four. Below the fold, the services grid and footer hold their own. The trust strip and the photo section clearly lose.

**Three biggest gaps against the board**
1. **No brand signature on the imagery.** Airtasker paints its blue into every photo (paint-stroke chairs, a jacket, leaves). DoorDash owns a color field and props. Our purple appears only as flat slabs behind photos. The photos themselves are graded gray and overcast and look generated or stock (hero kitchen still, the workshop owner, the painter).
2. **Too much near-black in a row.** Hero, trust, services, how, people and FAQ all sit on the same #0a0a0f with the same #1a1820 rounded cards. Only the violet business block and the footer break the run. The board alternates surfaces: white, yellow, blue, photo-split.
3. **Proof is shown as UI, never as people or numbers.** No rating, review, face of a business owner, count, or named business. Airtasker's trust shot sells with a "5.0 Overall Rating" chip plus "Job completed / Payment released" chips over a real face. Ours sells with three icon-and-text lines on black.

**What is missing (not what is too loud)**
- A visible nav CTA on the first screen. "Describe your task" in the nav is `visibility:hidden` until scroll, which leaves a ~200 px hole top-right where every board shot has a button.
- A light or warm secondary surface anywhere on the page.
- Floating proof chips over real photos, Airtasker style ("Payment released 2m ago", "$179"). Only one appears, "Work in progress" on the pressure-wash photo.
- Names, places and captions on the "Real jobs" photos. Nothing says who did the job, where, or for how much.
- Ratings, reviews and counts of any kind.
- Any atmosphere inside the dark cards: the glow, grain or inner imagery that pin7 and flowform use to make dark bento feel crafted.
- A display typeface with character. The page uses Manrope for everything. The board's heroes use a condensed display face (Airtasker) and a heavy all-caps face (DoorDash).
- A concrete offer in the hero. DoorDash says "$0 delivery fee on first order" and Airtasker lists four checkmarked benefits. "Your to-do list, handled." is a generic promise.

---

## 2. Side-by-side: would a stranger pick ours as the weakest?

- `sheet-first-1440.png` (t=16 s) and `sheet-first-1440-t00.png` (t=0): **Not the obvious weakest, but not safe either.** Ours is more complete than the Uber crop and has the most functional depth. A stranger judging "which feels like a brand I'd trust and enjoy" would rank it 3rd or 4th of 4, below Airtasker and DoorDash, roughly level with Uber. The right side is busy at t=16: chat panel, photo, purple slab and quote card all overlap, and the quote card runs to the fold.
- `sheet-first-390.png`: The mobile first screen is mostly demo UI. The photo is cropped to a forehead-and-glasses strip. Squeezed down, the board shots show more emotion. **A stranger would likely pick ours as the weakest on mobile.**
- `sheet-trust.png`: **Ours is clearly the weakest.** It is a thin strip of icon rows next to Airtasker's trust split and DoorDash's color-field split.
- `sheet-services.png`: **Holds up.** It is close to Uber's explore cards, and the 3D characters are on-brand. Not the weakest.
- `sheet-how.png`: Middle of the pack. Real product UI is a strength. Three equal dark cards with dead space at the bottom look flat next to pin7's lit bento and flowform's mixed tile sizes.
- `sheet-people.png`: **Weak.** Two gray photos on black with no copy, next to DoorDash's saturated, art-directed split and Airtasker's illustrated portrait.
- `sheet-biz.png`: **Holds up.** It uses the same pattern as Airtasker's become-tasker shot (color field, photo, UI card). It loses on photo quality and has no earnings proof chip.
- `sheet-faq.png`: The board has no direct analog. It is clean and neutral.
- `sheet-footer.png`: **Best section.** It is a direct, good answer to Pinverst's illustrated footer frame.

---

## 3. Per-section gut scores (replace E1–E8)

| Section | 1440 | 390 | Closest board shot | One-line reason |
|---|---|---|---|---|
| First screen / hero | 6.5 | 5.5 | airtasker-become-tasker, doordash-home-address-hero, uber-home-ride-form | Strong form and live demo. Flat purple slab, dull photo, crowded right side, hidden nav CTA. On mobile the demo swallows the screen and the photo is a sliver. |
| Trust strip | 4 | 4.5 | airtasker-trust-safety, doordash-dasher-safety-split | Three icon rows on black, no image, no proof. Clearly the weakest tile on its sheet. |
| Services | 7.5 | 7 | uber-explore-service-cards | Matches Uber's pattern. "Get a quote" is a faint text link where Uber uses a pill. Cards carry ~90 px of dead height. On mobile the CTA is dropped from the cards. |
| How it works | 6 | 5 | pin7-webflow-agency-dark-bento, flowform-studio-bento | Real UI. Equal tiles, dead space under cards 1–2, no atmosphere. On mobile, card 1 cuts the chat off mid-conversation. |
| Real jobs (people) | 5 | 5.5 | doordash-dasher-safety-split, airtasker-trust-safety | Two overcast photos and a heading, nothing else. The heading says "Real jobs" while the page footnote says examples are illustrative. |
| For businesses | 7 | 6 | airtasker-become-tasker | Right pattern. The photo reads AI/stock. The inset frame padding is uneven (about 8 px top/right, 0 left). No earnings chip. On mobile the photo is cropped to a head strip at the bottom. |
| FAQ | 6 | 6 | (none; airtasker-trust-safety for list rhythm) | Tidy accordion. The left column is empty below the heading. |
| Footer + closing CTA | 8 | 7 | pinverst-illustrated-footer-frame | Good illustrated frame. The backdrop around the frame is flat black where Pinverst uses a soft glow. Link columns are thin (2 items each). On mobile the input covers the lake-lights moment. |

**Overall: 6.0.** I am not confident a stranger would avoid picking ours as the weakest, especially on mobile and in the trust and people sections. So the score stays at 6, not above.

---

## 4. Verdict

The structure is right and the product story is clear: describe, intake, quote, reviewed, approve, proof. The demo is a genuine differentiator that none of the board shots have. What is missing is the brand and human layer the board runs on: warm, real photography with the brand drawn into it; at least one light or colored surface; and proof made of people and numbers instead of UI. Code can take this page to about 7.5. Getting past about 8 needs real assets and brand decisions from the founder.

## 5. What it would take to reach 9.5 next to the board

### A. Designer can still fix in code (ranked by score impact)
1. **Rebuild the trust strip as an Airtasker trust-style split** (1440: photo left 50%, heading and three points right; 390: photo on top). Put it on a light or warm surface to break the dark run. Float 2–3 proof chips over the photo: "Quote reviewed", "Payment released 2m ago", "Insured". Board: airtasker-trust-safety; doordash-dasher-safety-split for the color field. *(Trust 4 → 7)*
2. **Simplify the hero's right side** (1440). Let the photo fill the purple frame. Replace the full chat panel plus quote card stack with Airtasker-style small floating chips that cycle: one intake bubble, then the "$145.13 Reviewed" quote chip, at most two on screen. Keep the full demo for "How it works" or a "Try the demo" overlay. Show the nav "Describe your task" button at load. Trim the left column to H1, sub, input and one service-area line; move the "illustrative" disclaimer to the footer only. Board: airtasker-become-tasker. *(Hero 6.5 → 7.5)*
3. **Mobile first screen** (390). Put the photo above the demo at a usable crop, showing face and phone, at ~220 px tall with one chip over it. Collapse the demo to a single animated card instead of a 900 px panel, so headline, input and photo all fit in 844 px. Board: doordash-home-address-hero (one clear input over an image). *(390 hero 5.5 → 7)*
4. **"Real jobs" as a DoorDash-style split or captioned bento** (1440). One large photo with a saturated, warm grade (CSS filter or new export) next to a color panel with copy. Caption every photo with job, city and price chip ("Driveway wash · Kirkland · $180"). Add a proof-photo chip on the painter. Board: doordash-dasher-safety-split. *(People 5 → 6.5; more needs real photos, see B1)*
5. **How it works as an actual bento** (1440). Vary tile widths (e.g. 7/5 then 12), size each card to its content to remove the ~120 px dead space under cards 1–2, and add a soft radial violet glow inside each tile. On mobile, fade the chat out instead of hard-clipping it. Board: pin7-webflow-agency-dark-bento, flowform-studio-bento. *(How 6 → 7)*
6. **Draw the brand into the photos.** Add SVG violet line doodles or paint strokes over the hero, business and trust photos (on the faucet, toolbox, roller), the way Airtasker paints blue over the chair and jacket. A designer can draw this, but it needs founder sign-off as brand language (see B2). Board: airtasker-become-tasker, airtasker-trust-safety.
7. **Services polish.** Make "Get a quote" a white pill like Uber's "Details". Cut card height by ~60 px. On mobile, keep a chevron or pill per card. Board: uber-explore-service-cards. *(7.5 → 8)*
8. **Business block fixes.** Make the photo inset padding even on all four sides. Add a "Payment received · $90" chip and a "New request" alert chip on the photo (Airtasker's "$179" and "New job alert!"). On mobile, crop to show hands and phone, not just the head. Board: airtasker-become-tasker.
9. **Footer.** Put a soft violet/blue glow behind the frame instead of flat black (Pinverst's blurred backdrop). On mobile, place the input above the horizon or shrink it so the lake lights stay visible. Board: pinverst-illustrated-footer-frame.
10. **FAQ.** Use the empty left column for a small "Still stuck? Text us" support card, or a short line under the heading.

### B. Needs the founder (assets, brand, copy, product)
1. **Real photography.** This is the biggest single gap. Shoot or license warm, well-lit photos of a real Eastside homeowner and a real local business on the job (hero), finished jobs with permission (Real jobs), and a real business owner (for businesses). The current images read as generated or stock and are graded gray. No amount of code closes the distance to Airtasker or DoorDash photography.
2. **Brand language decisions:**
   - Is purple-on-black the brand, or does HustleXP need a light or warm secondary surface color?
   - Which display typeface for headlines? Manrope alone is too neutral next to the board.
   - Should there be a signature illustration or doodle style (the Airtasker paint-over equivalent)? The footer night-lake scene and the 3D service characters are two different illustration languages today; pick one direction.
3. **Social proof that is true.** Ratings, review quotes with names and faces, counts (businesses onboarded, jobs done), named local businesses or logos. The board's trust shots depend on these, and the page can't reach 9.5 without them. If pre-launch, decide what can honestly be shown (e.g. named pilot businesses).
4. **Hero copy and offer.** A concrete promise or offer at DoorDash or Airtasker strength (first-job incentive, price or quality guarantee, "quotes in under X hours"). "Your to-do list, handled." is generic.
5. **Truth of claims (product decisions).** Confirm "Every business shows proof of insurance", "HustleXP reviews each quote" and quote turnaround times as product facts. Decide whether the section can be called "Real jobs" while the page says examples are illustrative: use real jobs or rename it.
6. **Funnel decisions.** What the nav and footer destinations are (Sign in, My tasks, Blog, About), whether an app download belongs on the page, and the service-area messaging if the city list changes.
