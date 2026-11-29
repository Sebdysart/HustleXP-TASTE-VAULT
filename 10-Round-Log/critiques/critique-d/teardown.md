# Craft teardown: north-star-v2 / d

Page: `/home/claude/vault-new/09-Prototypes/north-star-v2/d/index.html` (served through Playwright request routing, Chrome, `?poster` for the static captures and no query for motion).
Bar: `05-References/external/` (pin7 bento, Uber service cards, DoorDash, Pinverst footer) and `05-References/landing/` (Linear, Stripe, Ramp, Mercury, Wise, Uber).

All measurements are CSS px at 1440 wide unless marked "390". They come from `getBoundingClientRect` / `getComputedStyle` (raw dump: `/home/claude/north-star/critique-d/scripts/measure.json`).

## Captures (`/home/claude/north-star/critique-d/teardown-shots/`)
- Full page: `full-1440.png` (1x, 8,527 px tall), `full-390.png` (2x, 12,462 CSS px tall)
- First viewport: `first-1440.png`, `first-390.png`
- Sections at 2x: `sec-{1440,390}-{nav,hero,trust,services,how,people,biz,faq,footer}.png`
- Hero motion at 0/2/4/6/8/10/14/16 s: `motion-1440-XXs.png`, `motion-390-XXs.png`; contact sheets `motion-1440-sheet.png`, `motion-390-sheet.png`; the "behind the scenes" state (about 12 s, which the 10 and 14 s frames skip): `motion-1440-review-state.png`
- Detail crops: `detail-hero-amount.png` (tabular "1" holes), `detail-how-drill.png` (generated-image artifacts), `detail-footer-horizon.png` (horizon seam)
- Scripts: `/home/claude/north-star/critique-d/scripts/{common,capture,measure}.py`

---

## Whole-page diagnosis in one paragraph
The page has a system on paper (`system.md`) but not on screen. Computed styles show **12 border radii** (spec: 4), **17 font sizes** (spec: 6 plus product numerals), **~11 button treatments**, **5 check-mark treatments**, **3 progress-bar implementations**, **5 sizes for the same "quote total" object**, and **5 quote/price cards** on one page. Every product surface is drawn at marketing scale (15 px body, 52–68 px totals, 800 weight), so the cards read as poster mockups, not shipped screens. Stripe and Linear shrink real UI to 11–13 px and let it bleed off a frame. Nearly every photo composition shows several moments of a job at once, and some contradict each other: "Proof ready" next to "Task completed", or "Payment complete" next to an unchosen quote. That reads as a stage set. The fixes are mostly subtraction.

---

## 1. Nav (`sec-1440-nav.png`, `sec-390-nav.png`)
- **Mark undersized and off-optical.** `hustlexp-mark.png` is a 1254² canvas whose bolt fills about 57% of the width, so the 28 px `<img>` draws a glyph about 16 px wide next to a 20/800 wordmark. The bolt looks like a favicon. Fix: crop the PNG to the glyph bounds (or ship an SVG) and render it at 24 px tall, with its optical centre on the wordmark's x-height centre.
- **Duplicate primary in the first viewport.** The nav outline CTA "Describe your task" (44 px, 16/700) and the hero violet "Describe your task" (48 px, 16/800) sit 560 px apart with the same label and two different treatments. Fix: hide the nav CTA until the hero input scrolls out (IntersectionObserver), then show it as the violet primary.
- "Demo" in the nav duplicates the chips directly below it and "Try the demo" (3 more instances). Drop it from the nav.
- 390: the nav has only "Sign in", with no menu and no CTA. That is acceptable, but "Sign in" (16/600 muted) is the only tappable thing in the bar, so it reads as the primary action.

## 2. Hero (`sec-1440-hero.png`, `first-1440.png`, `sec-390-hero.png`, `first-390.png`)
**Typography**
- H1 is 106/0.92/800, −0.05em, forced to 3 lines ("Your / to-do list, / handled."). Line 1 is one 4-letter word: a staircase rag, and it makes the H1 293 px tall. That height pushes the chips to y=759 and the stage caption below the 900 fold. Fix: 2 lines, "Your to-do list, / handled.", at 96 px with −0.04em. That saves about 100 px and the block reads as one statement.
- 800 at −0.05em closes the counters on "dl" and "nd" (see `sec-1440-hero.png`). At display size Manrope wants 700, or 800 at −0.035em.
- The location eyebrow (14/600, pin icon) sits 22 px above the H1 and runs 540 px wide. It is the first text the eye hits, and it is an address list. Fix: move it under the input as a 13 px line, or into the nav as "Eastside, WA".
- Hero total `$145.13` uses `tabular-nums` at 52 px. The tabular "1" sits centred in a full-width slot, leaving holes after "$" and after "." (`detail-hero-amount.png`, reads "$ 145. 13"). Fix: `font-variant-numeric: lining-nums proportional-nums` on every single display total. Keep tabular only in `.rows dd` columns. Optionally drop "$" and the cents to 0.6em.
- The quote card's "Separately stated sales tax / Confirmed at checkout" wraps to 2+2 lines with a ragged right column. It is legal copy in the hero's money shot. Fix: one line, "Tax at checkout", in `--ink-dim`, or drop the row from the hero card (keep it in How it works).

**Spacing and alignment**
- **Nothing in the left column aligns to anything in the stage.** H1 top is 190, chat panel top 232, violet field top 96. Pill bottom is 658 and panel bottom 684. Chips bottom is 759, field bottom 848. Pick one: panel top on the H1 cap line, or field bottom on the chips bottom.
- **The left column has 4 right edges:** eyebrow/H1 box 608, promise 516, pill 588, last chip about 553. Fix: one 540 measure for the promise, pill and chips.
- **The quote card breaks the page margin.** `.st-quote { right: -24px }` puts its right edge at 1416 px, 24 px past the 1392 content edge that the nav CTA and violet field share. Fix: `right: 24px` inside the field.
- **The fold cuts the stage.** Stage bottom is 896 and the quote card ends at 896. The caption runs 860–917, so the third line is below the fold at 900. Fix: stage height 800 → 720 and drop the caption (see the Copy section).
- **The violet frame around the photo is asymmetric:** top 40, right 40, bottom 108, left 136. The 108 px empty violet band under the photo has no job. Fix: equal 40 px insets, with the photo extended to 672 tall, or end the field 40 px under the photo.

**Composition and focus**
- Eye order at rest: (1) the H1, (2) the white input pill, (3) **the $145.13 card, which also breaks the margin**, (4) the chat panel. The chat, which is the product idea, comes fourth.
- **The resting frame shows no conversation.** After auto-scroll the panel holds only the "ready" card (`first-1440.png`). Every bubble has scrolled out, so the resting state looks like a form, not an AI intake. The `?poster` and reduced-motion frames are the same. Fix: at rest, pin the last Q→A pair (violet bubble plus assistant line) above a collapsed one-line request summary ("Repair a dripping kitchen faucet · 2 details").
- **The photo's story is hidden.** The photo is flipped (`scaleX(-1)`), so the background tradesperson (the "plumber", which is the whole point of the image) lands on the left 35%, under the chat panel. The quote card then covers the hands and phone. What remains is a man looking down. Fix: don't flip the image. Place the panel over the left wall and the card low-right, below the hands.
- Panel title "Repair a dripping kitche…" is truncated at 183 px and repeated in full 40 px below in the ready card. Fix: panel title "New request" (or the business name), and the full title lives once.
- The quote card shows "Selected" (pill) and "Selected. Payment comes next." (bar): the same state twice in 336 px.

**Product UI fidelity**
- The hero's floating card changes size and anchor between states: progress card 312 wide at `bottom:120`, review card 312 at `bottom:120`, quote card 336 at `bottom:0`. A real app keeps one sheet and morphs it (see Motion).
- The disabled "Send" in the composer is transparent text on `--inset`, so it reads as a label, not a button. Real chat UIs show a dimmed filled control.
- 15 px UI text and a 52 px total inside a 340 px panel are 1.3–1.5× what an app at that width shows. The result is a blown-up mockup. Stripe's checkout tiles use 11–12 px UI inside 400 px frames (`ref-howitworks-stripe-1440-1.webp`).

**Mobile (390)**
- The placeholder is clipped: "Tell us what needs doing." The ellipsis is cut, so it reads as a period. Fix: shorter placeholder ("What needs doing?") or a shorter button label ("Start").
- The promise wraps to 3 lines with the orphan "paying.". Fix: 16 px, or rewrite to 2 lines.
- The photo strip is 188 px and the chat panel laps 60 px over it, so the face is cut at the mouth. Fix: `object-position: 50% 25%` and `--lap: 32px`, or crop to head-and-phone.
- **The demo plays below the fold.** At 844 tall only the photo and panel header are visible, and the conversation starts at about y=650. The payoff (the quote) lands about 1,000 px down. Fix: move the example chips under the stage, and bring H1 to 52 px so the panel body is visible on load.
- The final state stacks a quote card inside the chat card inside the violet panel inside the canvas: 4 nested frames, 8 px apart, with a 60 px empty band above the composer. Fix: the quote replaces the log (not overlays it) at full panel width, with no second border.
- "Demo Plumbing / Co." wraps. Three status lines sit in one card ("HustleXP reviewed the quote", "Selected" pill, "Selected. Payment comes next.").
- After the stage: the location line at 17 px, then a 4-sentence 13 px disclaimer paragraph (`.m-fine`). It reads like terms of service.

## 3. Trust, "What you can count on" (`sec-1440-trust.png`, `sec-390-trust.png`)
- **Four moments of one job shown at once, two of them contradictory.** "Demo Assembly Co. sent a quote" (grey pending dot), "HustleXP reviewed the quote" (check), "$96.75" quote, "Proof ready, step 3 of 4", and "Task completed". A job cannot be "Proof ready" and "Task completed" at the same time. Fix: one floating card per figure, at most two, showing one moment.
- The pending dot (8 px `--ink-quiet` dot) sits next to past-tense "sent a quote". The state marker contradicts the copy.
- **Overhangs differ on every card:** c-review −40 left, c-done −24 left, c-quote +48 right, c-proof +40 right, and tops vary from −48 to +420. Fix: one offset token (32 px) for every floater that breaks a photo edge, used everywhere on the page.
- **Story mismatch.** The photo is an outdoor driveway hand-off with a clipboard. The cards are about an indoor bookshelf assembly with an indoor proof photo.
- The heading "What you can count on" is 64 px, `max-width: 10ch`, 2 lines, no muted line and no terminal punctuation. That is a different head pattern from every other section (see Cohesion).
- **The same sentence appears twice in one viewport.** Promise 3 is "HustleXP reviews each quote before you see it." and the card at left says "HustleXP reviews every quote before you see it". A third copy is in How it works. Cut two.
- Widows: "choose." (promise 1, 3 lines, last line 67 px) and "insurance." (promise 2). Fix: promise body `max-width: 34ch` and `text-wrap: pretty`.
- H2 top is 1080, figure top 1056. These are 24 px off, with no shared line. Fix: top-align the H2 with the photo's top (1104), or centre both.
- **Vertical rhythm:** stage bottom 896 → trust content 1056 is 160 px. Trust content bottom 1796 → services head 1996 is 200 px. Every later gap is 136. Fix: 136 everywhere (or 160 everywhere).
- Caption "Example updates from a HustleXP job." is right-aligned at 1440 and left-aligned at 390.
- 390: three cards cover about 55% of a 452 px photo, and "Task completed" hangs 32 px off the photo bottom into the caption's space.

## 4. Services (`sec-1440-services.png`, `sec-390-services.png`)
- **Forced wraps.** `.svc h3 { max-width: 9ch }` wraps "Furniture / assembly" inside a 660 px card while "Moving help" stays on one line in a 324 px card. Four of six titles wrap and two don't. Fix: remove `max-width` and give each card a one-line descriptor in 15 px `--ink-dim` (Uber's pattern, `uber-explore-service-cards.png`).
- **Inconsistent character scale and grounding.** Large cards: 214 px characters floating in about 660 × 300 with a dead centre. Small cards: the same 214 px characters jammed into 324 px. Drywall is cut at the thighs, mover and lawn are full-body, and feet land on different baselines (bottom 6 px, but the art's internal padding varies). Fix: normalise every PNG to the same figure height (feet-to-crown 220) on a shared floor line 24 px above the card bottom, with no cropped figures.
- **Six white "Get a quote" pills** (44 px, `--ink` fill) are the brightest objects in the section. They out-shout the headings, and on Lawn care and House cleaning they collide with the art. Fix: make the whole card the link and drop the pill (Uber keeps "Details", but at small size), or use an outline pill that inks on hover.
- The muted second line "Local businesses across the Eastside." is set at 64 px. A tagline at display size is as loud as the head, and it is the third "Eastside" on the page.
- The 3D Pixar characters are a third image language (documentary photos, 3D characters, painted night scene). The characters' violet trims match the palette, but they look like a different product. The founder needs to decide here (see Questions).
- 390: small cards flip the layout (art top-right at 108 px, title bottom-anchored) while large cards keep title-top and art bottom-right. Two card grammars in one grid. Card titles have different top positions ("House / cleaning" vs "Moving help").

## 5. How it works (`sec-1440-how.png`, `sec-390-how.png`, `detail-how-drill.png`)
**Typography and hierarchy**
- **The chat hierarchy is inverted versus the hero.** In `.ask-ui` the assistant's line is 18/700 while the customer bubbles are 15/500. In the hero both are 15/500. The same product shows two chat renderings.
- The quote card (`.qx`) repeats itself. "Quote before tax" appears twice and "$96.75" twice in one 448 px card, plus an explainer paragraph about tax and a tax row that wraps "Separately stated sales / tax". Fix: total, then service plus fee rows, then "Tax at checkout". Delete `.q-expl` and the repeated total row.
- "Business details" (13/700 `--lit`) under the business name reads as a link with no affordance.
- The `.bts` card is squeezed to 268 px, so "Demo Assembly Co. / sent a quote" and "HustleXP reviewed the / quote" wrap with an orphan.

**Spacing and alignment**
- **Insets start at a fixed `top: 188px`**, regardless of how long the copy above them is. In "Tell us…" the line wraps to 3 lines and leaves about 40 px before the screen. In "One clear request" it wraps to 2 lines and leaves about 70 px. Fix: put the inset in flow (`margin-top: 32px`) so the gap is constant.
- **The quote tile (787 × 956) has a dead left half.** Between the bottom of `.bts` (about y=600 tile-local) and "Payment complete" (about 1050) there are about 235 px of empty `--card`. Fix: run `.bts` → quote → `.paid` as one vertical timeline in the left column, or centre the qx card and put bts/paid as a stacked caption under it.
- The "Follow it to done" card (`.done-ui`, 375 px) sits on top of the proof photo and **hides the bookshelf**, the one thing the proof photo exists to show. Fix: photo left, card right with no overlap, or crop the photo so the shelf is on the visible 30%.
- Row heights are 470/470/540 (total 1,544 px of bento). The tiles are taller than their content (about 70 px empty under the request inset).

**Product UI fidelity**
- **"Payment complete" sits next to an unpressed "Choose Demo Assembly Co."** That is a time contradiction inside one tile.
- `done-ui` shows "Proof ready for review" (step 3 of 4) and also "Demo Assembly Co. completed the agreed work." Pick one.
- The completion code "246 810" (44/800, +0.02em) with the label "Satisfied with the work? Completion code" is a run-on label. Use "Completion code" as the label and move the question into the hint.
- **The drill photo (`t-work`) is visibly generated** (`detail-how-drill.png`). There is a pixelated blur patch over the drill battery, a pink glove fused into the bracket, a hand-drawn pen line on the wall, and video-still softness. It also shows a floating wall shelf on a bracket, not "anchoring a bookshelf". **This is the weakest image on the page.** Replace it or cut the tile.
- Tracker labels in `done-ui` ("Proof ready" bold vs "Complete") are about 10 px apart at 13 px. They read as one string.

**Mobile (390)**
- The section is **3,757 px (4.5 screens)**. The quote tile alone is about 1,000 px (bts card, qx card and paid card stacked). Fix: on mobile show qx only, with bts as one line above it and paid as one line below.
- The inset screens bleed `−8px` past the tile padding. That is intended, but the left/right bleed (8 px) differs from the bottom bleed (25 px).

## 6. People, "Real jobs, done by local businesses." (`sec-1440-people.png`, `sec-390-people.png`)
- **The headline contradicts the content.** "Real jobs" sits over three images that look generated, each wearing an "Example" tag. Either use real photos or retitle (see Questions).
- **Three floating-UI species on three photos:** a card (`ppl-ui`, 400 px), a 52 px pill (`ppl-chip`), and a card with a divider (`ppl-sched`, 340 px). Fix: one species (the pill) on the two small photos and the card on the large one.
- **State mismatch:** "Proof ready for review" on a painter mid-stroke with half the wall unpainted.
- **Grade inconsistency across the section:** the pressure-wash is cold and saturated green-grey, the painter is pale warm-white and low contrast, the truck is teal dusk. Against the hero's amber kitchen and the FAQ's night kitchen, that is 5 grades in 5 photos. Fix: one grade, with shadows pulled to the canvas hue (#07060B → lifted to about #141019) and highlights warmed 3–5%, applied to every photo.
- The head is a single 64 px line with no muted second line: head pattern 3 of 5.
- 390: `ppl-ui` covers the lower 40% of the large photo, including the wand and hands (the action). The two small photos have no UI, which is fine.

## 7. For businesses (`sec-1440-biz.png`, `sec-390-biz.png`)
- **Data contradiction on the same job.** Customer side: "Sat, Dec 5, morning" (How it works, People). Business side: "Sat, Dec 6, morning preferred", "Respond by Thu, Dec 4". Same bookshelf, same $90.00, different date.
- **Mixed nouns:** "Build your quote" → "Submit proposal" → "Proposal sent" → "HustleXP is reviewing your quote". Pick "quote".
- The card header packs "Example" tag + "Business opportunity" + "Opportunity available": "opportunity" twice in one row. Fix: the tag plus "New request".
- Left column: the H2 at 112 px top padding with copy, button and fine print leaves about 250 px of empty violet below. The block is top-heavy. Fix: centre the block vertically, or anchor the button to the bottom of the field.
- **It is the hero composition again** (violet field, photo, dark floating card overlapping the photo edge, small status chip). Repeating it lowers the hero's impact. Fix: in this panel, put the card fully on the violet (no photo overlap) and show the photo full-bleed on the right half.
- `bc-money` (1 px `--lit` border) and `bc-window` (1 px `--line-strong`) sit side by side at 12 px radius but don't look like the same control family (one input, one checkbox row).
- 390: `.bchip` overlaps the bottom edge of `.bcard` by about 10 px: two floating cards colliding. `.bcard` covers the man from chin to waist, including the phone he is "reading the request on".

## 8. FAQ (`sec-1440-faq.png`, `sec-390-faq.png`)
- "FAQ" is set at 64 px: a 3-letter acronym at display size, with no second line (head pattern 4). Fix: "Questions" plus the muted line, or 40 px.
- **The 5th price card on the page** (`$172.00`, at 40 px, the 5th size). It adds nothing an FAQ needs. Cut the figure, or keep the photo without the card.
- The flipped photo leaves the right about 40% as near-black cabinet, a dead rectangle under the card.
- **Three CTAs in the left column again** ("Describe your task" primary, "Try the demo" underlined link). This is the third way "Try the demo" is drawn (outline pill in How it works, lit underlined link here, footer link).
- The chevron controls are 44 × 44 at 12 px radius with an outline: a square outline control, while every other outline control on the page is a pill.
- A1 widow: "you." alone on line 4. Fix: `max-width: 58ch` and `text-wrap: pretty`.
- The list's top border aligns to the H2's box top, not its cap height, so it sits about 14 px above the "F".

## 9. Footer (`sec-1440-footer.png`, `sec-390-footer.png`, `detail-footer-horizon.png`)
- The H2 repeats the H1 verbatim ("Your to-do list, handled."), and it is the 8th "Describe your task" on the page. Fix: a closing line that moves the story forward, such as "Got a job this weekend?".
- **A horizon seam** (a 1 px lavender line across the full width at the waterline) is clearly visible at 1440 and 390. The reflections are vertical streak patterns. The painted night scene is a third image language.
- Link rows are 44 px (`min-height`) at 15 px, about 3× the leading of Stripe/Linear footers (`ref-footer-linear-1440.webp`). The heading-to-link and link-to-link gaps are nearly equal, so the headings read as list items. Fix: 32 px rows on desktop (keep 44 px hit areas through padding on touch only), with a 12 px heading gap.
- 390: the pill becomes a 2-row white block at 28 px radius (a new shape). The nav uses 3 list layouts (single column, single column, 2×2 grid). "Register your / business" wraps, and the legal line splits into 2 rows.

---

## Cross-page cohesion counts (1440, computed)
| Thing | Variants found | Spec |
|---|---|---|
| Border radius | **12**: 20, 12, 999, 3, 6, 16/6 (bubble), 11, 28, 13, 20/0, 22, 4 | 4 (12/20/28/pill) |
| Font size | **17**: 106, 68, 64, 52, 44, 40, 34, 28, 24, 20, 18, 17, 16, 15, 14, 13, 12 | 6 plus product numerals |
| Font weight | 4, but **800 is used 83 times** (H1, H2, card titles, buttons, chips at 15 px). Weight contrast is flat: everything is bold | 2–3 |
| Quote-total size | **5**: 52 (hero), 34 (trust), 68 (how), 28 (biz), 40 (faq); 390 adds 38/28/52/34 | 1–2 |
| Buttons | **~11**: violet pill 56 (btn-primary), violet pill 48 (ask-go), violet r12 48 (btn-violet), ink pill 44 (.go), ink pill full (btn-ink), white pill 56 (btn-white), outline pill 44 (nav), outline pill 48 (how-foot), quiet r12 44, send r22 44, square outline r12 44 (faq-chev), plus a link-plain | 4 |
| Status chips | **6**: .pill 26/r13/800, .bc-status 26/r13/**700**, .tag 22/r6, .q-sel 44/r12 bar, c-done pill 54, ppl-chip pill 52 | 2 |
| Check marks | **5**: 24 tinted circle (.ok), 22 tinted circle (.mk), bare lit check (bchip, bc-window, q-reviewed), outline-circle check (.paid), grey dot (.dotmk) | 1 |
| Progress bars | **3**: 7-segment .bar; 4-segment .tracker with 13/700 labels; 4-segment .track with **12/600** labels | 1 |
| Floating-card padding | **~9**: 14, 14/18, 16/18, 18, 18/20, 20/22, 22, 24, 14/16 | 2 (compact 16, regular 20) |
| Section-head pattern | **5**: two-line muted (services, how), single line with period (people), 2-line 10ch with no punctuation (trust), acronym (FAQ), on-violet question (biz) | 1 |
| Price/quote cards | **5** (hero, trust, how, biz, faq) | 2 |
| "Describe your task" | **8** instances | 3 (nav-after-scroll, hero, footer) |
| "Example" / "made up" disclaimers | 8 tags + 5 disclaimer sentences (stage-cap, t-cap, how-foot, biz-fine, m-fine) | tags plus 1 footnote |
| "reviews every/each quote before you see it" | 3 | 1 |
| Eastside town list | 2 full lists plus 2 other "Eastside" mentions | 1 |
| Shadow | 1 (`--lift`). This is the one thing that is fully consistent. | 1 |

## Imagery summary
- **Three image languages:** documentary-style photos, 3D Pixar characters (services), and a painted night lake (footer). There are also five different grades among the photos.
- **Generated tells:** the drill still (blur patch, fused glove, wall scribble) is unshippable. The people photos are plausible but uniformly "stock-cinematic". Paired with "Real jobs", they invite scrutiny.
- **Photos meet frames well** (20 px radius with an inside hairline, and a concentric 28/8/20 in the biz and footer panels). The problem is what sits on top of them: cards cover the subject's hands or face in the hero, people, biz and done tiles.

## Motion (`motion-1440-sheet.png`, `motion-390-sheet.png`, `motion-1440-review-state.png`)
- **0 s:** the panel is about 85% empty: one bubble fading in, a "One moment…" placeholder, and a progress card reading "New request · 1 of 7". The first painted frame (the one people actually see on load) is an empty black box. Fix: the first message is already on screen at t=0, with the first assistant question typing in by 600 ms.
- **0.5 s:** the progress card crossfades in (320 ms opacity plus 10 px rise). That is fine.
- **2 s:** the panel title snaps from "New request" to a truncated title. Text swaps should crossfade (120 ms) or not happen.
- **4–8 s:** the composer types at 22 ms/char, which is good. Two waiting signals run at once ("One moment…" placeholder plus "Reading your message" dots); keep one.
- **6–10 s:** the progress card is bottom-anchored and re-rendered by `innerHTML`, so its top edge **jumps upward** about 70 px per update with no height transition. Only the new fact rows rise 4 px. Fix: animate the height (FLIP) or top-anchor the card.
- **~10.5–13 s:** "Behind the scenes": three beats, each arriving already checked at 800/900 ms intervals. The one moment that should communicate waiting (the copy says "Quotes usually take hours") has no pending state. Fix: each beat appears as a spinner or dot first and resolves to a check 400 ms later.
- **~13 s:** review card (312 wide, `bottom:120`) → quote card (336 wide, `bottom:0`). The floating card **moves 120 px down and grows 24 px** in a crossfade, which reads as a swap, not a progression. Fix: one sheet with a fixed anchor, the content crossfading inside and the height FLIP-animated.
- **15.7 s:** "Choose" is pressed (140 ms scale 0.98), then the whole card is re-rendered and the pill, button and bar snap to "Selected". Fix: 200 ms colour transition on the pill and the button morphing into the selected bar.
- **15.9 s:** the run ends, there is no loop, and the replay icon appears. The resting frame then shows no conversation (see Hero).
- **One easing curve** (`cubic-bezier(.2,0,0,1)`) at 120/200/320 ms everywhere, with a single 80 ms stagger. It is competent but monotone. Stripe's checkout motion (`motion-stripe-checkout-ui.mp4`) staggers 40–60 ms per row and uses a softer curve on height.
- **390:** the whole sequence runs below the first viewport. At 10 s the top line of the scroll is half-cut ("Repair a dripping kitchen faucet" clipped at the panel top) despite the `toLatest` guard.

## Copy-in-UI
- The disclaimer load is heavy: "Example" tag ×8, plus stage-cap, t-cap, how-foot, biz-fine, m-fine and the review-card note. Together they read as a legal page, not a product.
- "Separately stated sales tax / Confirmed at checkout" ×2 and "Quote before tax" ×5 are compliance phrases, repeated.
- "The business is completing the agreed scope." appears twice ("Work in progress", how and people).
- "Demo X Co." business names ×8. Demo-named businesses signal "fake" louder than any tag. Use plausible names plus one tag.

---

## The ten changes that move the page most toward 9.5 (ranked)
1. **Rebuild the hero resting state and stage geometry.**
   - Keep the last Q→A pair visible above a one-line request summary, so the product idea is visible without motion.
   - Make the floating card one sheet: fixed anchor inside the field (`right: 24px; bottom: 40px`), content crossfades, height FLIP-animated, so the jumps disappear.
   - Stage 800 → 720, with equal 40 px photo insets and no 24 px margin overhang.
   - H1 on 2 lines at 96/700/−0.04em, with the eyebrow moved under the input.
   - Un-flip the photo so the tradesperson is visible, with the card below the hands.
2. **Cut to two quote cards** (hero and How it works). Remove the trust c-quote, the FAQ quote card and the bts duplication. Use one total style everywhere: `lining-nums proportional-nums`, 56 px desktop / 40 px mobile, with tabular figures only in rows. Rows read "Service · Fee · Tax at checkout", with one "Quote before tax" per card.
3. **One moment per composition, with consistent data.** Trust: one card on the photo (plus at most one chip). Quote tile: remove "Payment complete", or show it after a pressed "Choose". Done tile: "Proof ready" without "completed the agreed work". Painter: "Work in progress". One date (Sat, Dec 5) everywhere, including the business card.
4. **Replace the drill still and grade every photo with one LUT.** Shadows go to the canvas hue and highlights warm by 3–5%. Either get real photos or retitle "Real jobs…" (see Questions). Fix the footer horizon seam.
5. **Draw product UI at product scale.** Inside every product card: 13–14 px body, 12 px labels, 600 titles (not 800), totals 40–56. Let one surface per tile bleed off the tile edge inside a device or window frame (Stripe/Linear). This single change turns the mockups into screens.
6. **Collapse the component zoo.**
   - Radii: 12 → 4.
   - Buttons: 11 → 4 (violet pill 52, outline pill 44, in-product r12 44, text link).
   - Chips: 6 → 2 (tag, status pill).
   - Checks: 5 → 1 (22 px tinted circle).
   - Progress bars: 3 → 1 (the `.tracker`, 13/600 labels).
   - Card padding: 2 values (16/20).
   - FAQ chevrons become pills or bare chevrons.
7. **One section-head pattern.** 56 px/700 head plus an inline muted continuation in the same size, Stripe-style ("How it works. From one message to a finished job."), or a 24 px muted subline. Apply it to trust, people and FAQ. Rhythm: 136 px between every section, including hero→trust (now 160) and trust→services (now 200).
8. **Services grid.**
   - Remove the 9ch wraps and add a one-line descriptor per card.
   - Normalise characters to one height on one floor line, with no crops.
   - Make the card the link: no 6 white pills, or outline pills.
   - Use the same layout on mobile for every card size.
9. **How-it-works bento.**
   - Insets in flow at a constant 32 px under the copy.
   - The quote tile left column becomes a compact timeline (no 235 px void).
   - The done tile puts the photo and the card side by side so the shelf is visible.
   - Rows sized to content (no 70 px empty under the request).
   - Mobile collapses to qx plus two one-liners, from 3,757 → about 2,200 px.
10. **Disclaimer and repetition pass.**
    - Keep the "Example" tags on product surfaces plus one footnote line at the end of How it works. Delete stage-cap, t-cap, biz-fine and m-fine.
    - "Describe your task": 8 → 3, with the nav CTA appearing only after the hero scrolls.
    - Remove the repeated "reviews every quote" lines and the second town list.
    - Give the footer a new line, not the H1.
    - Rename "Demo X Co." to plausible names.

## Questions only the founder can answer (ranked by leverage)
1. **Can we get real photos of real Eastside businesses on real jobs (even 6–8 phone shots from pilot providers)?** If not, the "Real jobs, done by local businesses." headline has to go. Every generated photo caps the page below 9.5, because the product is trust.
2. **What is the minimum legally required disclaimer?** Is one footnote plus "Example" tags enough, instead of 5 disclaimer sentences and "Demo X Co." names? Can examples use plausible fictional business names?
3. **Can we state the fee plainly?** Every example is exactly 7.5% (10.13/135, 6.75/90, 12/160). "7.5% platform fee, shown before you pay" is a stronger trust line than three rows of fee arithmetic. Is the fee fixed?
4. **Which image language owns the brand: photos, the 3D characters, or the painted night scene?** Pick one primary and at most one accent. A 9.5 page has one.
5. **Is "Every business on HustleXP shows proof of insurance" true at launch for every provider?** It is the strongest promise on the page, and it can only stay if it holds.
6. **Is the bolt the final mark?** It is a glossy raster with about 43% padding. A flat vector mark at 24 px is needed for the nav and favicon. Is a wordmark lockup coming?
7. **What should the primary verb be: "Describe your task" or "Get a quote"?** Both are used as CTAs. The services cards say "Get a quote" and everything else says "Describe your task".
8. **Which services are actually live at launch?** "Car detailing" and "Flooring" in the chip row sit next to a FAQ that says the intake tells you when something isn't offered.
9. **Should the completion code appear on the marketing page?** It is a safety mechanism. Showing "246 810" with a long instruction may raise more questions than it answers.
10. **Is the business side ("Register your business") open now, or waitlist?** That decides whether the violet business panel deserves the second-most-prominent slot or should drop to a footer band.
