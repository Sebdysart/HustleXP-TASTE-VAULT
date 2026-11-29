# HustleXP landing: round E (craft and cohesion)

Round D (one dark system) is rated 5.5/10 by the founder and two critics. The direction is settled: **dark page, violet from the crystal logo, the live AI intake demo in the hero, product UI over people photos.** Don't change the direction (no light/white sections, don't move the demo out of the hero). Make it feel like a top-tier company built it: one system actually enforced, product UI that looks like a real app, one coherent story, no hedging, and half the length on phones.

Hard rules: do NOT modify any git repo, push, publish or spend money. Write only in `/home/claude/vault-new/09-Prototypes/north-star-v2/e/` and `/home/claude/north-star/work-full-e/`. Don't edit existing vault files or other round folders. Serve files into Playwright via request routing; a local http.server may be refused.

## Read
- Round D: `/home/claude/vault-new/09-Prototypes/north-star-v2/d/` (index.html, system.md, processed images); source and scripts in `/home/claude/north-star/work-full-d/`. Copy and continue.
- **The two critiques, in full:** `/home/claude/north-star/critique-d/teardown.md` (pixel-level, with measured values and a component-variant table; captures in `teardown-shots/`, data in `scripts/measure.json`) and `/home/claude/north-star/critique-d/impression.md` (blind, vs the board; sheets in `impression-shots/`).
- The board: `/home/claude/vault-new/05-References/external/` and `05-References/landing/` (Stripe, Linear, Ramp, Uber for how real UI is drawn).
- `/home/claude/north-star/rules-ns.md`, `/home/claude/vault-new/01-Principles/Brand-from-the-Mark.md`, `04-Surfaces/Landing-Copy-Deck.md`.
Load the `anthropic-skills:frontend-design` skill.

## What to do (apply the teardown's ranked ten, plus these decisions)
1. **Enforce the system, measurably.** Write the final token list first. Target: 4 radii, at most 7 font sizes, 800 weight only for display and section heads (titles 600–700, body 400–500), 2 button styles (+ text link), 1 chip, 1 check mark, 1 progress component, 1 card, 1 floating card. Re-run the variant count at the end and report it next to round D's.
2. **Product UI at app scale.** Product cards drawn like Stripe/Linear show real UI: 13–14px text, totals 28–40px, 500–600 weights, proportional figures at display sizes (fix "$ 145. 13"), tabular figures only in aligned columns. They should look like screenshots of a shipped app, not posters.
3. **One story, consistent data.** One job carries the page after the hero (pick bookshelf or faucet and use one set of dates, one price, one timeline). Each composition shows ONE moment (no "Proof ready" and "Task completed" together, no "Payment complete" beside an unchosen quote, no "Proof ready" on someone mid-stroke). At most two quote cards on the page (hero and How it works), one number style.
4. **Hero.**
   - The resting state after the animation shows the conversation (a real exchange: question, answer) with the reviewed quote card, not a form-like summary.
   - The first painted frame shows the first customer message, never an empty panel.
   - Don't mirror the photo if it hides the tradesperson; the person who carries the story must be visible.
   - Nothing past the page margin. The H1 on two lines ("Your to-do list, / handled."). The stage caption above the 900px fold or removed (see 6).
   - Smooth state changes: cards don't jump; size changes animate within the Motion scale; "Behind the scenes" beats arrive pending, then check.
   - **390:** the demo must be visible on the first screen (the conversation starts within the first 844px).
5. **No hedging in the visible layer.** One "Example" tag on the hero demo only; one honest page-level note in small type near the demo and in the footer ("Examples show how HustleXP works; businesses and prices are illustrative."). Replace "Demo Plumbing Co." etc. with neutral role labels such as "Local plumbing business" (no invented company names that could pass as real). Remove every other "Example" chip and "made up" sentence.
6. **Repetition:** "Describe your task" at most 3 times (nav, hero, footer); "HustleXP reviews every quote before you see it" once in copy (the demo's own beat may say "HustleXP reviewed the quote"); the town list once in full (hero) and short elsewhere ("Eastside").
7. **Length:** phone page at most 8 screens (≤ 6,800px at 390). How it works at most 3–4 tiles, one big visual and one sentence each, ≤ 1,300px on phones (Flowform/pin7). Services: compact Uber cards (~180px desktop), whole card clickable, one small affordance, no repeated pills.
8. **Imagery:** drop the AI-looking drill photo; one colour grade for every photo (write it in grade.py and apply to all); fix the 1px seam in the footer scene. Keep the 3D characters for now (a founder question).
9. **Keep:** dark canvas and surface ladder, the two inset violet fields, the demo's script/pacing/pause/replay/take-over/hand-off/reduced motion, the people band, the business split, the FAQ, the footer scene and closing input, locked copy.

## Loop
Build → capture 1440 and 390 → put next to the board shots and the round D captures → fix → repeat until the teardown's ten are all done and you'd defend every section. Hygiene: scanner 0, contrast on rendered pixels at 390/768/1024/1280/1440, 44px targets, focus, reduced motion, no horizontal scroll, the overlap checker 0.

## Deliver
`/home/claude/vault-new/09-Prototypes/north-star-v2/e/`: `index.html`, `first-1440.webp`, `first-390.webp` (2x), `full-1440.webp`, `full-390.webp`, processed images (≤300 KB each, ≤6), `system.md`. Report: the variant counts (D vs E), page heights (D vs E), what you did per teardown item, honest gut score, weakest section.
