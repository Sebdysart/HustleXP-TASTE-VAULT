---
tags: [hustlexp, design, prototype, landing, review]
---
# North star, round 0: independent review

Reviewed 2026-11-24 against [[Quality Scorecard]], [[Brand from the Mark]], [[Landing Page]] (Rhythm map), [[Landing Copy Deck]] and [[Landing References]]. I captured every page myself (Python Playwright, Chrome, 390×844 at 2x, 768, 1024 and 1440×900; full pages, first screens, A's hero moment at six points, and each page under `prefers-reduced-motion: reduce`). Working captures, measurements and the logo-swap copies are outside the vault in `/home/claude/north-star/review-r0/`.

## Verdict
**A, "The strike", is the strongest direction and the one to develop.** It is the only page where the product works on the first screen at both widths. The request card fills in from the typed bookshelf request and then lights up, which teaches "lit means ready" in the first five seconds. The same bookshelf runs from that card to the proof photo, so A carries the bolt's mirror and the logo-swap test best. Its weak spot is the desktop hero layout, not the idea: the 2×2 grid (headline, photo, composer, card) reads as four separate blocks next to Uber's single unit. **A combination would be stronger: A's strike inside C's framed photo stage.** That means C's single rounded frame with the dusk photo and the trust band attached, A's composer and request card in the frame's dark half, and B's unframed how-it-works columns. B's quote-in-the-hero is redundant with how it works, and it gives up the dusk opening.

Score: **A 8.6 (19/22), B 8.2 (18/22), C 8.2 (18/22).** Only A clears the 8.5 ship bar, and only just. No page has a 0 anywhere. The three pages share the same kit below the hero, so they tie on most checks and differ mainly in the hero.

## Scores
| # | Check | A | B | C |
|---|---|---|---|---|
| 1 | Reference test (lowest section) | 1: hero at 1440, how it works, footer | 1: hero at 1440, trust at 1440, how it works at 390, footer | 1: how it works, footer |
| 2 | Hierarchy | 1: at 1440 the photo and the lit card compete with the headline in a 2×2 grid | 1: at 1440 the $96.75 card (32px figure, lit edge, as tall as the copy column) is as loud as the headline | 1: at 390 the 232px photo leads, then the headline |
| 3 | Violet discipline | 2: 1 violet fill per page; lavender only on the ready card, links, focus and "Price details" | 1: the example quote's edge is lit at rest, but nothing is selected or ready, so it's decoration | 2: 1 violet fill; the composer lights only once it holds text |
| 4 | System fidelity | 2: every gap, radius and size on scale (scan of computed styles: no off-scale values) | 2: same | 1: two values off: the 17px intake radius and 12px tracker labels (under the 13px floor in [[Type]]), both copied from the kit |
| 5 | No tells | 2: scanner P0 0 · P1 0 · P2 0; no visual tells | 2: scanner 0 findings | 2: scanner 0 findings |
| 6 | Truthful copy | 2: deck strings plus one acceptable new line | 2: deck strings plus two acceptable new lines (one hedged) | 2: deck strings only |
| 7 | Real imagery | 2: approved photos, subject visible at every width | 2: approved assets only; no hero photo | 2: the best phone crop of the three |
| 8 | Product as illustration | 2: the v3 request card in the hero, v3 states in how it works | 2: the v3 quote card in the hero | 2: v3 states in how it works; the hero shows the real composer |
| 9 | Accessibility | 1: all text passes (lowest 5.7:1, the button). Footer links "Blog" 31px, "Terms" 37px, "About" 43px wide | 1: same footer targets | 1: same, plus "Privacy" 43px; no skip link; the FAQ is rendered by JS (empty without it) |
| 10 | Mobile first screen | 2: composer top 270px, button 411px, area line inside the composer; the card lights up on screen | 2: composer 269px, button 410px | 2: composer 542px, button 630px, area line 747px; no dead band |
| 11 | Motion | 2: one hero moment (~4.0s, plays once), every transition 120/200/320ms on the standard curve; under reduce: 0 animations, finished state | 2: one moment (rows rise, edge fades), on scale; under reduce: 0 animations | 2: feedback only, on scale |
| | **Total** | **19/22, 8.6** | **18/22, 8.2** | **18/22, 8.2** |

**Measured, the same on all three pages:**
- Section gaps are 64 at 390 and 128 at 1440 everywhere. Hero to trust is 32/64 on A and B, on purpose: it reads as the hero's fine print.
- Every focus stop has a 2px `#B69CFF` ring, and the composer shows its ring on the box. Keyboard order follows the reading order. A and B start with a skip link; C doesn't.
- Lowest rendered contrast: 5.7:1 (white on `#7C3AED`), the placeholder 6.9:1, all 13px dim labels 8.7:1. C's text over the photo measured 12.0:1 (lead) and 17.3:1 (headline) at 768, 1024 and 1280.
- Both videos are paused, showing their posters, under reduced motion. Without it, the night sky plays only when it's on screen.

**Reference test by section (390 / 1440):**

| Section | A | B | C | Why |
|---|---|---|---|---|
| Hero | 2 / 1 | 2 / 1 | 2 / 2 | C at 1440 sits next to Thumbtack as one calm framed unit, without Thumbtack's stats. A's grid floats the photo top-right over a ~190px empty band above the headline. B's quote card with its "What comes back" caption is busier than anything in Uber's hero |
| Trust strip | 2 / 2 | 2 / 1 | 2 / 2 | B leaves one-word widows ("it.", "front."). C's band attached to the hero frame is the Opendoor structure done well |
| Services | 2 / 2 | 2 / 2 | 2 / 2 | The kit, identical on all three; the phone 3×2 grid matches Uber |
| How it works | 1 / 1 | 1 / 2 | 1 / 1 | At 390 all three stack every step: 2,211 / 1,800 / 2,124px, where the Rhythm map asks for one step at a time and Mercury's 2,071px phone shot is marked "too long". A and C nest cards inside step cards, leaving ~150px empty at the bottom of steps 1 and 3 at 1440. B's unframed columns are the closest to Ramp and Stripe |
| The work | 2 / 2 | 2 / 2 | 2 / 2 | A and B frame it like Square; C runs it edge to edge like Apple's band (acceptable, but it breaks the page's framed language) |
| For businesses | 2 / 2 | 2 / 2 | 2 / 2 | Quiet and one action. A uses a card, B and C a hairline band |
| FAQ | 2 / 2 | 2 / 2 | 2 / 2 | A Ramp clone |
| Footer | 1 / 1 | 1 / 1 | 1 / 1 | A "Support" column that holds one link, also called "Support". At 390 A's and C's 16:9 strip puts the play button on the horizon; B's 5:2 crop is better |

## Side by side
Hero at 1440, with Uber and Thumbtack:
![[r0-compare-hero.webp]]
C looks the most considered and the most like a finished product page. A looks the most like HustleXP: no reference has a request card answering the composer. B looks the most templated: its hero is a text column next to a pricing widget, a common SaaS layout. Next to Uber, A's two rows of side-by-side blocks look assembled rather than composed.

Phone first screen, with Uber and Thumbtack:
![[r0-compare-phone-first.webp]]
A and B match Uber's form-first rule. A goes further: the first screen shows what happens after you type. C matches Thumbtack, a photo first and then the form.

How it works at 1440, with Airtasker and Mercury:
![[r0-compare-howitworks.webp]]
All three beat the references on honesty: real states and the same bookshelf. B is the lightest. In A and C, the card inside a card is heavier than Mercury.

Footer at 1440, with Linear and Moov:
![[r0-compare-footer.webp]]
The night-sky card gives our footer more character than either reference. The link block under it is thinner than Linear's and has the Support/Support duplicate. All three pages share it. The trust-strip sheet (with Wise and Opendoor) is in the work folder, so the vault holds only the files the brief asked for.

## Gate A: logo swap
I swapped the mark for a grey ring-and-square placeholder and the name for "Northfield" in copies outside the vault. I replaced "HustleXP" in the visible copy too, so only the design was judged. Then I looked at all three at 390 and 1440.

**A.** It mostly passes. Without the mark, the page still has a behaviour no other company's page has: a composer types a request and a card answers it, and the card's edge turns lavender only once it's ready. If you type your own text the edge goes dark again, so the lavender clearly means something. The bookshelf from that card comes back as the proof photo, and the page closes on the violet night sky. What gives it away as generic is the frame around those ideas: dark canvas, one violet button and kit sections look like any careful dark SaaS page. The purple-accented 3D characters and the night strip do most of the brand work below the hero.

**B.** It fails. With the mark gone, the first screen is a generic headline-plus-pricing-widget layout. A fintech or a moving company could ship it with their own numbers. The lit edge on a quote nobody has chosen reads as a decorative border, so it doesn't teach "lit means ready". There is no dusk photo, so the dusk-to-night arc starts halfway down the page with an overcast montage. The bookshelf story survives, but only in how it works.

**C.** It partly passes. The dusk kitchen photo and the night-sky close give the clearest dusk-to-night arc of the three. Still, a photo-led hero with an input over the image is exactly Thumbtack's and Angi's pattern: with "Northfield" in the nav it reads as a well-made home-services site, not as HustleXP. Nothing lights up until the visitor types 12 characters, and nothing on the first screen shows the bookshelf turning into a request.

## Brand rules from [[Brand from the Mark]]
| Rule | A | B | C |
|---|---|---|---|
| 1. Lavender only for lit (active or ready) | Pass: the card lights when ready and goes dark when the visitor types | Fail: the example quote is lit at rest, unselected | Pass, but weak: the composer lights at 12 characters, which means "has text", not "understood" |
| 2. One violet button per screen | Pass (measured 1 fill; "Post a task" is secondary) | Pass | Pass |
| 3. Surfaces are deep faces, flat | Pass | Pass | Pass |
| 4. Upper-left light | Partial: the cleaner photo is lit by overhead pendants with a window on the right; the characters pass | n/a in the hero; the characters pass | Partial, same photo |
| 5. Crisp radii | Pass | Pass | Minor: 17px radius on the intake (kit copy) |
| 6. Bolt structure and mirror | Strongest: you ask (composer → card), the crossbar (the quote in the centre column of how it works), it gets done (proof, montage, night). The request card at the top mirrors the proof at the bottom | Bent: the crossbar moves into the top blade, and step 2 of how it works shows "Your task is scheduled" under "Approve the quote", so the page's calm middle has no quote | Standard: the three parts are there, but the top blade has no request, so the mirror is weaker |
| 7. Dusk to night | Pass (on phones the dusk photo comes after the card) | Weak: no dusk opening | Strongest |
| 8. "Clear" used two or three times | Once ("a clear request") | Once, even though the direction is "Clear price" | Once |
| Never list | Pass: the mark appears twice (nav, footer); no bolts, diagonals, facets or gradients | Pass | Pass |

## Copy against the deck
Every deck string is used word for word on all three pages: the hero, trust line, services, how it works, the work, for businesses, the FAQ and the area line. Product strings come from [[Product States v3]] and footer labels from the [[Landing Kit]]. No numbers, ratings or counts appear anywhere. "Demo Assembly Co." is labelled as a demo, and Sat, Dec 5 2026 really is a Saturday.

**New copy:**
- **A:** "HustleXP turns what you write into a request a local business can quote." (the card's waiting line). Acceptable: it's true to the intake. The card values "Assemble a bookshelf", "Flat-pack bookshelf" and "Living room" come from the v3 state. Acceptable.
- **B:**
  - "What comes back: a quote like this" is acceptable but chatty.
  - "Demo data for a flat-pack bookshelf, not a real business." is true but hedged, against the deck's "never hedged" voice. A small "Example quote" label would be enough.
  - Step 2 pairs the title "Approve the quote" with the "Your task is scheduled" state. That isn't false, but the title and the picture disagree.
- **C:** none visible. It drops "Nothing is booked until you approve it." from under the composer. The trust band covers it, but [[Landing References]] rule 3 asks for that line right under the action.

## Conversion: which hero gets a phone visitor typing fastest?
All three put the composer on the first screen, and each needs one tap to start typing.
- **B** is the fastest to the field: an empty composer at 269px, nothing moving.
- **A** is just as high (270px) and is the one most likely to finish intake: the visitor sees what their words turn into before they type, which answers "what happens next?". There are two risks:
  - The strike ends with the example as the textarea's real value, in full ink, so it looks typed. A visitor may press "Describe your task" without writing anything. None of the three textareas has a `name`, so nothing carries over yet.
  - The sequence takes about 4.0s to light up. Most of that is typing, and impatient visitors will tap mid-way. Tapping does stop the demo and select the text, which is handled well.
- **C** is the slowest: the composer starts 270px lower, below the photo, and there is no reassurance line.

I'd rank A first for intake completion, B a close first for time-to-first-keystroke, and C third.

## Fix list for A (most score-moving first)
1. **Hero, at 1024 and up (checks 1 and 2, +2): make it one unit.** Use C's single rounded frame (`.hero-frame`), with the dusk photo filling the right half. Stack the headline, line, composer and request card in the left half on the photo's dark side, with the trust strip attached as the frame's bottom band. Stop aligning the headline to the bottom (`.hero-copy { align-self: end }`) to remove the ~190px empty band above it.
2. **How it works at 390 (check 1): one step at a time,** as the Rhythm map says. Use the kit's accordion (titles as rows; the open row shows its state), which cuts the section from 2,211px to about 900px. At 1280 and up, drop the outer `.step` frame and background (B's unframed columns), so the v3 cards aren't nested and steps 1 and 3 lose their empty bottoms.
3. **Footer (check 1): fix the link block.** Merge the one-link "Support" column into "Company" (Support, Contact, About, Blog) or rename it "Help" and give it Support and Contact. At 390, crop the night strip to 3:1 (B's crop) so the play button sits on sky, not on the horizon.
4. **Footer targets (check 9): give every `.foot-link` at least 44px of width,** with `padding-inline: 8px` and a matching negative margin so the visual alignment holds ("Blog" is 31px, "Terms" 37px, "About" 43px today). That puts all 11 checks at 2 except check 1.
5. **Strike outcome (conversion and honesty):**
   - When the strike finishes, show the example in the placeholder colour (`--hx-night-ink-dim`) until the visitor edits it, so it can't pass for their own words.
   - Add `name` to the textarea when Martin decides carry-over.
   - Shorten the sequence to about 2.5s (type at 20ms a character, or start from "I need a flat-pack bookshelf" already typed), so the card lights before most visitors act.
6. **Trust strip at 1440 (check 1): remove the two-word widows** ("see it.", "up front.") with `text-wrap: balance` on the lines, or a 32ch measure.
7. **Phone hero (checks 7 and 2):** use C's tighter crop (the subject's face and hands) for the photo under the card, so the dusk band reads at a glance instead of showing lamps over a dark room.
8. **"Clear", the brand word (brand rule 8):** used once today. A second use ("a clear price") would need Sebastian's OK as new copy, for example on the "See the price first" line.
9. **Asset gap, for Sebastian:** both approved hero photos show cleaning or painting, but the story is a bookshelf. A dusk assembly photo would close the bolt's mirror (a request at the top, the same job finished at the bottom).

Related: [[Landing Page]] · [[Quality Scorecard]] · [[Brand from the Mark]] · [[Landing References]] · [[Landing Copy Deck]]
