# Craft teardown: north-star-v2/e

Page: `/home/claude/vault-new/09-Prototypes/north-star-v2/e/index.html`
Captures: `/home/claude/north-star/critique-e/teardown-shots/`
Scripts (capture and measurement, read-only against the page): `/home/claude/north-star/critique-e/scripts/` (`cap.py`, `cap2.py`, `measure.py`, `m2.py`, raw numbers in `measure-1440.json` and `measure-390.json`).

**Gut score: 6.5 / 10.** The system is disciplined: 4 radii, 7 rendered sizes, 3 weights, 1 elevation, 2 border alphas. What keeps it from 9.5 is craft and truth. The product UI reads as a well-kept mockup, not a shipped app: generic "Local … business" identities, a storefront glyph as the avatar, inert violet buttons, and a request card that does not show the scoping it advertises. The hero's motion pumps the sheet's height four times and contradicts the page's own 4-step model with a 7-step bar. The imagery has three rendering languages (glossy 3D, overcast documentary photos, painterly night scene) and the photos are undersampled. Geometry near-misses (8–9 px) across the hero make it feel assembled rather than designed.

## Captures

| What | File |
|---|---|
| 1440 first screen (poster) | `d1440-first.png` |
| 1440 full page (lazy images loaded) | `d1440-full.png` |
| 1440 sections | `d1440-sec-{nav,hero,trust,services,how,people,biz,faq,footer}.png` |
| 1440 hero detail at 2x | `d1440x2-hero-chat.png`, `d1440x2-hero-sheet.png`, `d1440x2-hero-progress-sheet.png`, `d1440x2-hero-review-empty.png`, `d1440x2-hero-review-beats.png`, `d1440x2-nav.png` |
| 1440 hero animation at 0/2/4/6/8/10/12/14/16/18 s | `d1440-anim-NNs.png`, contact sheet `d1440-anim-contact.png` |
| 390 (2x) first screen, full page, sections | `m390-first.png`, `m390-full.png`, `m390-sec-*.png` |
| 390 animation | `m390-anim-NNs.png`, contact sheet `m390-anim-contact.png` |
| 390 service card head clip (2x) | `m390x2-svc-headclip.png` |

Animation times are measured from a fresh `hxDemo.play('faucet')`. The run reaches state `review` at about 10 s, `quote` at about 14 s and rests at 16.1 s.

## Measured system (computed styles of visible elements, `?poster`)

- Rendered text sizes, 1440: 84, 48, 32, 20, 16, 14, 12. **The H1 is 84 px, not the 88 px in system.md** (`--fs-display: 84px`, line 43). That is token drift. At 390: 44, 32, 28, 18, 16, 14, 12.
- Weights: 500 ×56, 600 ×75, 800 ×9.
- Radii: 10 ×10, 20 ×27, 28 ×3, pill ×36. Clean.
- Shadows: 1 (the lift) ×7. Clean.
- Borders: `.08` ×23, `.14` ×18, lit ×1.
- **Backgrounds: 10 distinct fills.** canvas, inset, card, raised, violet, lit-tint, white-14 track, lit, ink pill (#F5F4F2), pure white. Ink #F5F4F2 for the ask pill and #FFFFFF for the business button are two different whites side by side in the system.
- **Icon strokes: 4 widths (1.6, 1.8, 2, 2.2) across 4 sizes (12, 16, 18, 20).** Icon tiles come in 36 (avatar) and 40 (promise) sizes.
- Page height: 5,830 at 1440 and 6,743 at 390.

---

## 1. Nav (`d1440x2-nav.png`)

- **Dead 197 px on the right.** `.nav-cta` is `visibility:hidden` before scroll but still takes layout space (x 1203–1392, 189 × 48 plus an 8 px gap). "Sign in" therefore floats at x 1119–1194, 198 px short of the right gutter, with nothing beside it. This is the first thing a designer sees. Fix: give `.nav-cta` `position:absolute; right:0` while hidden, or reveal it by animating `max-width` from 0. Alternatively keep "Sign in" flush right and slide the CTA in to its left.
- The nav links, Sign in and the CTA are all 16/600. Sign in should drop to 14/600 so it reads as a utility next to "How it works" and "For businesses".
- There is no "Services" anchor, though services is the second section and the biggest one.

## 2. Hero, 1440 (`d1440-first.png`, `d1440x2-hero-chat.png`, `d1440x2-hero-sheet.png`)

**Composition and focus.** Eye order: (1) the violet field (512 × 656 of #7B1AFB, the largest saturated mass on screen), (2) the face in the photo, (3) the white ask pill, (4) the H1, (5) the chat. The H1 loses the first read to a colored rectangle. The field, the primary button, the customer bubbles and the selected example chip are all the same violet, so the CTA has no hue of its own. The ask pill (#F5F4F2, the brightest object on the page) is what saves the CTA.

**Geometry near-misses** (each is close enough to look like an error):
- Top lines: field top 96, photo top 136, H1 box top 160, chat panel top 168. The panel sits 8 px under the H1 box, which reads as a missed alignment. Fix: panel top = H1 box top (160), or field top + 40 (136) so it aligns with the photo.
- Bottom lines: chat panel bottom 688, hero-meta bottom 697, photo bottom 712, field bottom 752. The panel and the copy column miss by 9 px. Fix: end the panel at 697, or end the copy at 688.
- **The overhang rule is not what the page does.** system.md says "one overhang: 24 px". Measured: the chat crosses the field edge by **112 px** (panel right 992, field left 880) and covers **72 px** of the photo. The sheet hangs **134 px** below the field (752 → 886) and sits 16 px inside the field's right edge. Three different overlap amounts, none of them 24. Fix: chat right edge = field left + 24 (panel `left: calc(var(--pl) - 40px - var(--cw) + 24px)`, or widen the field leftwards). Sheet right edge = field right + 24, sheet bottom = field bottom + 24.
- **The stage ends at 886 on a 900 px screen.** The sheet's bottom edge kisses the fold. The trust row's divider (934) never appears in the first screen, so the first viewport promises nothing about price, insurance or review. Fix: cut the stage to ≤ 780 tall (photo 432 → 400 wide, sheet hang 24) so the trust row peeks above the fold.
- **The bottom-left is dead.** The copy column ends at 697 while the stage runs to 886: a 190 × 600 px empty block bottom-left, against a busy right side.

**Typography.**
- H1 84/0.98/800/−0.035em, two lines ("Your to-do list," 600 px, "handled." about 340 px). The rag is fine; restore 88 px per the token.
- Lead 20/1.5/500 in 500 px, two lines. "Review a local business's quote before choosing and paying" is three verbs and reads like a ToS. See copy.
- **The area line orphans "Issaquah."** (14 px in 520 px: "…Kirkland, Sammamish and / Issaquah."). Fix: `max-width: 480px` with `text-wrap: balance`, or shorten to "Serving Redmond, Bellevue, Kirkland, Sammamish and Issaquah."
- The note "Examples show how HustleXP works…" (12/500 dim) sits 6 px under the area line with a 24 px indent. It reads as part of the address.

**Chat panel (product fidelity).**
- **The resting frame hides the problem statement.** `restView()` scrolls the log 127 px, so "My kitchen faucet keeps dripping…" is off-screen. Anyone who arrives after 16 s, or sees the poster, meets the chat mid-conversation at "From the spout. It's a single-handle faucet." Fix: in the resting state show the first customer message plus the ready row (collapse the middle Q&A into a "2 more messages" divider), or rest at scrollTop 0.
- Widows in the bubbles: "faucet." and "sink." are alone on line 2 of 270 px bubbles. The 86 % max-width forces them. A shipped chat app shrink-wraps the bubble, which Chrome cannot do for wrapped text. Use `text-wrap: balance` on `.bubble` and `.say`.
- The assistant line "Here's the work in your request. Add or correct anything below, or continue to the details." is 4 lines of 14 px procedure, and **no "continue" control exists in the panel**. Fix: "Got it. Here's your request:" (one line).
- In the ready row, the 12 px description orphans "spout." Shorten it to "Single-handle faucet, drips from the spout."
- The panel has 3 nested depths (raised panel → inset log → card-colored ready row with its own border) and inside 344 px it looks stacked. Drop the ready row's border, or its background.

**Sheet (quote).**
- **The avatar is an 18 px stroked storefront glyph in a 36 px `--inset` tile.** It reads as a hole in the card (darker than the surface it sits on) and as a placeholder. No shipped marketplace shows a business this way. Fix: a 36 px photo or monogram avatar (r 10), the name at 14/600, and a 12/500 dim meta line ("Insured · 4.9 · 38 jobs").
- **The trust row says "Each quote shows the scope, the time and the price". The hero quote shows neither scope nor time.** Its rows are Service price / Platform fee / Sales tax only. The How tile's quote has a Timing row the hero's lacks: same component, two schemas. Fix: one schema everywhere, with a scope line under the business name ("Replace cartridge, test for leaks") and a Timing row.
- **The end state "Selected" is a lit-tint fill with lit text and a lit-tint check circle.** At a glance it reads as a disabled button. The emotional peak of the demo ends on the weakest-looking control. Fix: on select, keep the violet fill, swap the label to a check + "Quote chosen", and add a 12 px dim line under it: "Payment comes next."
- $145.13 at 32/600 with proportional lining figures is right. "Quote before tax" 12/600 with the "Reviewed" chip on the same row is right.

## 3. Hero motion (`d1440-anim-contact.png`, `d1440x2-hero-progress-sheet.png`, `d1440x2-hero-review-empty.png`)

Timeline as captured: 0 s first bubble with an empty chat (two thirds of the log blank); 0.3 s the sheet appears as a 1-step "Your request / New request" card *below the violet field, in black space*; 2–8 s typing, thinking and facts; ~10 s the sheet swaps to "Behind the scenes" with 0 beats (label and note only); 10–13 s beats arrive pending → checked; ~14 s the quote; 16 s "Selected".

- **The sheet's height changes four times** (progress ≈ 90 → ≈ 230 with facts → review ≈ 130 → +beats ≈ 250 → quote 315), anchored at the bottom. Its *top* edge pumps up and down over the photo. At 6–8 s it covers the man's hands and phone, which are the photo's story point. Fix: give the sheet a fixed 315 px height (the quote's) from the first frame, top-anchored at field bottom − 160, and crossfade the content inside it. Height then never animates.
- **The empty review frame** (`d1440x2-hero-review-empty.png`, ~10 s) shows "Behind the scenes" plus the disclaimer and nothing else for 360 ms, then the first beat arrives as a pending ring. Fix: enter the review layer with beat 1 already pending.
- **"Your request / New request"** duplicates the panel header "New request" in the same viewport at 0–2 s.
- **The 7-step bar contradicts the page.** The hero says "1 of 7 / 2 of 7 / 3 of 7 steps done" and never names the steps. The progress is then thrown away when the review starts, so it never completes. Everywhere else the page uses 4 steps ("Step 2 of 4: in progress", "Step 3 of 4: proof ready"). On mobile the poster frame shows **"3 of 7 steps done" above a quote marked Selected**. Fix: one 4-segment lifecycle (Describe · Quote · Approve · Done) across the hero, the status card and the proof card. Describe fills while chatting, Quote fills at review, Approve fills on "Selected".
- The beats are set in 14/600, heavier than every chat line, so three semibold status lines shout louder than the conversation. Use 14/500 ink-muted, with the check as the only accent.
- The disclaimer "Quotes usually take hours to arrive. The demo shortens the wait to a few seconds." is honest, but it plants "hours" in the hero at the moment of delight. Move it under the quote at 12 px after the quote arrives, or drop it (the page note already says the example is illustrative).
- Easing and durations are consistent (`.2,0,0,1` at 120/200/320). Typing at 22 ms/char is believable. The 50 ms fact stagger is good. The choreography problem is *what* moves (sheet height), not how.
- The first quote appears at ~14 s. Most visitors scroll before then; the poster frame carries the hero.

## 4. Hero, 390 (`m390-first.png`, `m390-sec-hero.png`, `m390-anim-contact.png`)

- **Photo strip crop:** a 148 px strip at `object-position: 50% 33%` shows the man from the eyebrows to the nose. The chat panel (−24 px overlap) covers his mouth, and the phone in his hands is gone. The person who is the point of the photo is decapitated at the jaw. Fix: either 200 px with `object-position: 50% 62%` (face + phone), or drop the strip and let the violet panel hold only the chat.
- The H1 at 44 px fills 300 of 358 px. There is room for 52 px (two lines still fit: "Your to-do list," measures about 6.8 em).
- The first screen ends on the quote total; the rows and button sit below the fold. Acceptable, but the panel is 580 px fixed, so it scrolls internally *and* the page scrolls: two scroll layers on a phone.
- **The example chips sit 736 px below the input they serve** (input bottom 322, chips top 1078) because the stage is ordered in between. Fix: `order` the examples directly under the ask (before the stage), as a horizontally scrolling chip row.
- Ask pill: "What needs doing?" plus the full "Describe your task" button in a 358 px pill leaves the input 150 px of tappable width. Use "Start" or an arrow on phones, or stack the way the footer does. Either way, make hero and footer match; they currently differ.
- Nesting: on mobile the quote card is a raised surface *with the lift shadow* inside the inset log inside a raised panel inside the violet field. That is four depths, with a drop shadow inside a scrolling list. Remove the shadow from `.m-card`.

## 5. Trust row (`d1440-sec-trust.png`, `m390-sec-trust.png`)

- It is not visible in the first screen at 1440 (top 934 > 900); see the hero geometry.
- **Uneven copy blocks:** 3 lines / 2 lines / 1 line ("…before / you choose.", "…proof / of insurance.", one line). The row looks unfinished. Fix: rewrite to equal length (two lines each at 36ch) or set all to one line.
- Orphans at 390: "of insurance.", "see it.", "you choose." (two-word last lines).
- The icons-in-40 px-tiles pattern is the most template-looking element on the page (the generic SaaS feature row). The tile also uses `--card` with `--line`, the in-flow card treatment, at icon scale: a fifth "boxed" thing. Fix: drop the tiles and set a 20 px lit icon inline before the title, or replace the icons with micro product fragments (a fee row, an insured badge, the Reviewed chip) so the promises reuse the product's own UI.
- "Every quote reviewed" / "HustleXP reviews each quote before you see it." does not say what review means. Fourth use of "review" on the page with no definition (see the founder questions).

## 6. Services (`d1440-sec-services.png`, `m390-sec-services.png`, `m390x2-svc-headclip.png`)

- **The figures touch both card edges.** The 168 px images sit 25 px from the top with the art's floor on the card's bottom border, so feet sit on the border line and heads come within about 10 px of the top. At 390 the 96 px figure starts at **−11 px**, so heads cross or clip at the card's top border (`overflow:hidden`; see `m390x2-svc-headclip.png`). Uber's cards (board: `uber-explore-service-cards.png`) float the object with ≥ 16 px of air on every side. Fix: 1440 figure 136 px, `bottom: 12px`. 390: figure 72 px, vertically centred, `bottom: 4px`.
- **Inconsistent figure mass.** The assembler is a wide, crouched pose with a chair and blueprint (fills about 150 px wide). The cleaner and mover are thin standing poses (about 70 px wide). The drywall figure holds a plan sheet out to the edge. Optical weight varies about 2× from card to card. Fix: normalize by bounding-box area, not by box height, or commission one pose family.
- **Text and art collide:** the text box ends at x 288 and the image box starts at x 256 (32 px overlap). "Beds, desks, shelves and dressers" ends at about x 296; the assembler's knee is at about x 315. Nineteen pixels of air at body size.
- About 70 px of empty band mid-card between the descriptor and "Get a quote". "Get a quote" ×6 is filler. Fix: drop it and use whole-card hover (raised fill, already there) plus a 16 px arrow top-right. The card height becomes 136.
- Mobile cards have no affordance (`.svc-go` hidden, no chevron). Add a 16 px chevron at the right, before the figure.
- Copy drift: the moving card says "Loading and heavy lifting"; system.md lists "Loading, unloading and heavy lifting".
- The "More services" row: a 14 px dim label followed by six 44 px outline pills. They are the same component as the hero example chips, which do something different (play the demo). At 390 they wrap into 3 ragged rows (176 px tall). Make it a single horizontally scrolling row on phones.

## 7. How it works (`d1440-sec-how.png`, `m390-sec-how.png`)

- **Unequal fill.** Of each shot's visible 393 px, content ends at 302 (chat, **91 px empty**), 320 (quote, **73 px empty**) and 385 (proof, full). Three sibling tiles with three densities. Because the bottom crop is a hard cut on the tile edge (`margin-bottom:-28px`) with no fade, it reads as a cropped card, not a bleed. Fix: the shot height follows the tallest content (proof, 385), the chat gets the ready row, and the quote gets a scope line and identity row. Bleed with a 48 px canvas-colored fade, or don't bleed at all.
- **App-scale UI on a flat tile reads as a mockup.** Stripe's tiles (board: `ref-howitworks-stripe-1440-1.webp`) render product UI at about 75 % scale with 11–13 px text, layered over a colored field, so it reads as a screenshot. Here it is 14–16 px on #15121B over #15121B: the same flat dark rectangle as the services cards above. Fix: scale the shots to 0.85, sit them on an inset field with a faint violet radial at the bottom (the board's dark bento, `pin7-webflow-agency-dark-bento.jpg`), and overlap a second surface in one tile (quote + Reviewed toast).
- **The quote tile's "Choose this quote" is a full violet primary** (48 px, `.btn-primary`), the strongest violet on this screen. It is a `<span>`: it looks clickable and does nothing. Same for "Send a quote" in the business card. Fix: make in-product buttons in illustrations visibly part of the illustration (render the illustration at 0.85 scale, so the button is 40 px and 14 px), or link the tile to `/demo`.
- **The proof tile omits its own action.** The tile line says "…then confirm the work is complete", but the card has no "Confirm complete" button; it ends on a caption. Fix: add the action row (primary "Confirm complete", secondary "Ask a question").
- Redundant captions: "Proof ready for review" + "Step 3 of 4: proof ready". Change the caption to "Step 3 of 4".
- The tile 2 line "A local business sends its quote. / You choose." breaks mid-thought (second sentence alone on line 2). Either one line or balance.
- The head row is "How it works" (48/800) with "Try the demo" baseline-aligned 1,000 px away at the right edge. The link points to `/demo` while the hero *is* the demo. At 390 it becomes an orphan link under the head. Fix: delete it, or make it "Replay the demo" scrolling to the hero.
- 390: the chat shot is 168 px and shows 2 of 5 messages, cut mid-card. Tile 1 is mostly header. Fix: 240 px with the ready row in view.

## 8. People band (`d1440-sec-people.png`, `m390-sec-people.png`)

- **"Real jobs, done by local businesses."** sits directly over imagery the page itself calls illustrative ("businesses and prices are illustrative"). If these are not HustleXP jobs, the head is a false claim; if they are generated, it is worse. Fix: rename (for example "Jobs like these, across the Eastside") or use real job photos.
- **Pressure washing is not a listed service** (not in the six cards or the six pills). The hero photo of the band shows a job you cannot book.
- **Resolution:** both sources are 1280 × 720. `.ppl-a` displays at 885 × 480 CSS (needs 1770 px at 2x) and `.ppl-b` covers at 0.67 scale (853 px of a 443 px box). Both are visibly soft on retina. The 16:9 1280 × 720 sizing suggests video-frame stills. Fix: sources ≥ 2400 px on the long edge.
- Grade (mean luminance / spread / saturation): wash 92 / 44 / 34, paint **116 / 62 / 24**. The painter frame is the brightest and least saturated image on the page and reads washed out next to the rest. Hero 94 / 40 / 36 (flattest), biz 109 / **77** / 40 (most contrasty). Mean luminance is normalised; contrast and saturation are not. Fix: normalise luminance spread to about 55 ± 5 and saturation to 32 ± 4.
- The status card ("Work in progress", a 4-segment bar, "Step 2 of 4: in progress") repeats itself and carries no job, business or time. It is a 280 × 94 floating label, not app UI. At 390 it is 232 of 358 px wide (65 %) and covers the subject's legs and hose. Fix: "Driveway pressure wash · Arrived 9:12 am" with the business avatar, 4 named segments and no caption. At 390: 200 px wide, bottom-right.
- Asymmetric treatment: the left photo carries UI and the right carries none. Either give the right photo a proof thumbnail chip or let the band be pure photography; a single small card reads as an afterthought.

## 9. For businesses (`d1440-sec-biz.png`, `m390-sec-biz.png`)

- **The card contradicts the pitch.** The lead says requests "arrive already scoped". The card shows Location, Timing and the customer's *raw first sentence*, with none of the scoping the intake produced (about 6 ft, anchor with the included wall strap, still boxed, living room). The section's whole value proposition is missing from its own illustration. Fix: under "The customer wrote", add "Scoped by HustleXP" with the 3 fact rows (`.facts`, the same component the hero sheet uses).
- **Two primaries in one field:** the white "Register your business" (48) and the violet "Send a quote" (48, full-width inside the card), 56 px apart. The inert one is the louder of the two. Fix: as in the How section, render the in-card button at illustration scale, or as an outline.
- **Photo inset is 8 px here and 40 px in the hero.** These are the page's only two violet fields; one frames its photo with 40 px of violet, the other with 8. Pick one: either 40/40 or 8/8, with the same hang rule.
- Head "Run a service / business on / the Eastside?" is forced to 3 lines by `max-width: 11ch`. system.md says section heads are one line, so this is the only multi-line head at 1440. The rag ends on a two-word line. Fix: `max-width: 14ch` (2 lines: "Run a service business / on the Eastside?").
- Empty violet: 180 px between the card's right edge (544) and the photo (724), and 56 px between the button and the card. The card is capped at 440 in a 612 px column. Fix: card width = column width − 48, or overlap the card onto the photo by 24 (the hang rule) so the two halves interlock.
- The customer quote orphans "room.”".
- 390: the card (x 36) and the photo (x 22) are misaligned by 14 px. The photo is 184 px and crops out the phone, which is the subject. It sits after the card, so the relationship (a man reading this request) is lost. Fix: photo first at 240 px with `object-position: 60% 45%`, then the card overlapping its bottom by 24, both on the same 20 px inset.
- `.req .rows dd { font-variant-numeric: normal }` makes "Bellevue 98004" and "Sat, Dec 5" proportional, so they don't align with the tabular quote rows elsewhere. That is fine for text, but this is the only `dd` style override.

## 10. FAQ (`d1440-sec-faq.png`, `m390-sec-faq.png`)

- **The left column is 432 × 513 px of nothing** under "Questions". Fix: put a support block there (a 14 px line "Still stuck? Text us at …" with a secondary button), or move to a single 8-column centred list.
- Answers are capped at 60ch (601 px) inside an 864 px row: 263 px dead on the right of open answers.
- The chevron sits 12 px in from the list's right edge (centred in a 44 px box), so it does not align to the hairline end. Right-align the glyph: `.faq-chev { justify-items:end; width: 44px; margin-right: 0 }`.
- Five questions, and the two a skeptic asks first are missing: "Who are these businesses / how are they vetted?" and "What does 'reviewed' mean?". "What does it cost?" dodges the number (the fee is 7.5 % in both examples: 10.13/135 and 6.75/90).
- "Nothing is booked until you approve it." appears verbatim in the hero composer and in FAQ answer 2.

## 11. Footer (`d1440-sec-footer.png`, `m390-sec-footer.png`)

- This is the best section. The night-lake scene in the 8 px frame matches the board (`pinverst-illustrated-footer-frame.jpg`).
- It is a third rendering style (painterly illustration) on a page that already mixes 3D toys and overcast documentary photos.
- The link rows are 44 px tall for 14 px text (2 links = 88 px, 4 links = 176 px). The columns look sparse and uneven. At 390, "Company" sits 16 px under "My tasks" and visually merges with the group above. Fix: 32 px rows on desktop (44 px hit area kept with padding overlap), and 24 px of space before each group head on mobile.
- The legal row centers the page note between "© 2026 HustleXP / HUSTLR LLC" and "Privacy / Terms". Three alignments on one line. Move the note under the copyright, left-aligned.
- At 390 the footer ask stacks into a radius-20 box with a full-width button, but the hero ask stays a single-line pill. Same component, two layouts at the same width.

---

## Cohesion counts (distinct variants)

| Thing | Count | Notes |
|---|---|---|
| Card fills | 4 (card, raised, inset, lit-tint) | fine |
| Background fills | 10 | two whites (#F5F4F2 ask pill, #FFFFFF business button) |
| Button looks | 9 | violet primary, white-on-violet primary, full-width inert violet (q-btn, Send a quote), selected tint, outline 44, icon ghost 44, send circle 44, nav text pill, FAQ row. The inert full-width violet is the problem. |
| Chip looks | 2 + choice pills | the example choices and More-services pills are the same component doing different jobs |
| Icon stroke widths | 4 (1.6, 1.8, 2, 2.2) | pick 1.8 for 16–20 px, 2.2 only for the 12 px check |
| Icon tile sizes | 2 (36, 40) | |
| Photo-in-field insets | 2 (40 hero, 8 business) | |
| Overlap amounts | 3 (112, 134, 24 stated) | |
| Progress models | 2 (7 steps hero, 4 steps elsewhere) | |
| Quote schemas | 2 (with and without Timing) | |
| Section-head grammar | 3 | question ("What can we help you with?", "Run a service business…?", "What's on your list?"), label ("How it works", "Questions"), sentence with period ("Real jobs, done by local businesses.") |
| Image styles | 3 | glossy 3D characters, documentary photos, painterly scene |

## Copy-in-UI: filler and repeats

- "what needs doing" ×5 (lead, both placeholders, tile title "Tell us what needs doing", and "What needs doing? Use your own words" labels). Plus "Describe your task" ×3 visible.
- "review/reviewed" ×6 with no definition.
- "Serving the Eastside" ×2, plus "on the Eastside?".
- The illustrative-examples note ×2 (hero, footer).
- "Get a quote" ×6.
- "Work in progress / Step 2 of 4: in progress", "Proof ready for review / Step 3 of 4: proof ready": caption repeats title.
- "Local plumbing business opened your request": role labels read like placeholders in sentence position.
- "continue to the details" refers to a control that doesn't exist.
- "Quotes usually take hours to arrive. The demo shortens the wait…": apologetic inside the hero.

---

## The ten changes that move the page most toward 9.5 (ranked)

1. **Give every product card a real identity and the promised schema.** Replace the storefront glyph and "Local … business" with a photo or monogram avatar (36 px, r 10), the business name (14/600) and a meta line (12/500 dim: "Insured · 4.9 · 38 jobs"). Add a one-line scope ("Replace cartridge, test for leaks") and a Timing row to *every* quote, hero included. This makes the trust promise ("scope, time and price") true on screen. It needs founder answer 1.
2. **Re-choreograph the hero sheet.** Fixed 315 px height from frame one, top-anchored, content crossfading inside it, so the height never animates. Replace the 7-step bar with the page's 4-step lifecycle (Describe · Quote · Approve · Done) and keep it on the sheet through the quote. Enter the review with beat 1 already pending. End on a confident "Quote chosen ✓" in violet with "Payment comes next" under it, not the tint state.
3. **Fix the hero geometry so it reads as designed.** Panel top = H1 top (160), panel bottom = copy bottom (697). Chat crosses the field by 24, not 112. Sheet hangs 24 below and 24 right of the field, not 134 and −16. Total stage ≤ 780 so the trust row shows in the first 900 px. Fix the nav's reserved 197 px so "Sign in" sits flush right.
4. **Make the business card show the scoping it sells.** Add "Scoped by HustleXP" with the 3 facts under "The customer wrote". Demote the inert "Send a quote" (illustration scale, or outline) so "Register your business" is the only primary in the field. Interlock the card with the photo by 24 px. On mobile: photo first (240 px, phone in frame), card overlapping it.
5. **Unify imagery.** One grade with contrast normalised (luminance SD about 55, saturation about 32; today 40–77 and 24–40). Re-source the people band at ≥ 2400 px. Make the hero's background figure legible as a plumber (uniform, tool bag, under-sink posture). Decide the characters' fate (founder Q2/Q8): if they stay, remove the HustleXP-purple uniforms that imply staff and normalise pose mass.
6. **Kill dead affordances.** "Choose this quote" (How tile) and "Send a quote" (business) are 48 px violet primaries that do nothing. Render in-illustration buttons at 0.85 scale, or wire the How tile to the hero demo. Enforce one live violet primary per screen.
7. **Rebuild the How tiles as screenshots, not mockups.** Product UI at 0.85 scale (11–13 px) on an inset field with a faint violet radial, equal content fill (tallest = 385 px, no 91 px or 73 px voids), a soft 48 px fade instead of the hard crop, and the proof card ending in its real action ("Confirm complete").
8. **Service cards: air and consistency.** Figures at 136 px (1440) / 72 px (390) with ≥ 12 px clearance top and bottom (no head clip at 390, no feet on the border). Normalise optical mass. Drop "Get a quote" ×6 for a corner arrow. Add a chevron on mobile. One horizontally scrolling row for More services on phones.
9. **Type and copy pass.** Restore H1 88. Unify section-head grammar (all statements without periods, or all questions). Fix the widows (Issaquah., faucet., sink., spout., boxed?, room.”, of insurance., see it.) with `text-wrap: balance` on bubbles and short paragraphs plus rewrites. Remove "continue to the details". Remove caption-repeats-title. Change "Real jobs" unless they are. Define "Reviewed" once. Put the fee % in the cost FAQ.
10. **Mobile hero order and crop.** Example chips directly under the input (horizontal scroll). Photo strip 200 px framing face and phone. No drop shadow on the in-log quote card. Same ask layout as the footer. The progress in the poster frame must match the quote state (never "3 of 7" above "Selected").

Also worth doing, below the top ten: fill the FAQ's empty left column; add the vetting and "reviewed" questions; make the status card a real job row; tighten the footer link rows to 32 px.

## Questions only the founder can answer (ranked by leverage)

1. **Can the page show real, consented pilot businesses** (name, face or logo, rating or job count, insurance status) and real job photos, or must everything stay illustrative? This decides #1, #5, the "Real jobs" head and whether the product UI can ever look shipped. It is the single biggest blocker to 9.5.
2. **Who does the work: licensed local businesses or individual pros ("hustlers")?** The copy says businesses; the 3D characters wear HustleXP-purple uniforms, which implies staff. Positioning, characters, the business section and the trust row all hang on this.
3. **What exactly does "Reviewed" check** (price against market, scope matching the request, license or insurance, fee math)? The page says "review" 6 times without a definition. We need one sentence to put in the chip, the trust row and the FAQ.
4. **Is "Every business shows proof of insurance" verified at launch,** and is it insurance only or also licensing (Washington contractor registration for plumbing)? It is the strongest claim on the page and needs to be literally true.
5. **Can we publish the platform fee as a number** (both examples imply 7.5 %)? "What does it cost?" currently dodges it, and a stated number is a trust lever.
6. **Do the 3D characters stay as a brand asset?** If yes, budget a consistent pose set (same mass, no uniforms, or uniforms that read as the businesses' own). If no, the services cards need photos or object renders.
7. **What are the real lifecycle steps in the product** (the 7 checklist steps vs a 4-stage job lifecycle)? The hero and the rest of the page must show one model, by name.
8. **Quote turnaround:** is there a target ("most quotes within N hours") we can state instead of "Quotes usually take hours"?
9. **Payment timing:** does payment capture at approval or release on confirmation? It decides the proof card's action ("Confirm complete" vs "Confirm and release payment") and the business section's "take payment at checkout".
10. **Service list:** is pressure washing offered? The people band shows it and the list doesn't. Which six services lead at launch?
