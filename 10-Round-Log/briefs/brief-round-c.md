# HustleXP landing (north-star mode): round C

You continue the full landing page another designer built in rounds A and B. A fresh blind reviewer scored round B at 6.5/10 by gut (rubric 15/16), with the parity cap not lifted: the page has every ingredient but still looks a notch thinner than the founder's reference board. Your job: round C, close that gap.

Hard rules: do NOT modify any git repo, push, publish or spend money. Write only in `/home/claude/vault-new/09-Prototypes/north-star-v2/c/` (deliverables) and `/home/claude/north-star/work-full-c/` (working files). Don't edit any existing vault file or the a/ and b/ folders. Serve files into Playwright via request routing; a local http.server may be refused.

## Start from
- Round B: `/home/claude/vault-new/09-Prototypes/north-star-v2/b/index.html` and its processed images. Its source and build scripts are in `/home/claude/north-star/work-full-b/` (src.html, demo.js, build.py, common.py, contrast.py, a11y.py, first.py, full.py; also `/home/claude/north-star/work-full/` make_footer.py, make_hero390.py). Copy them into your work folder and continue from there.
- The review: `/home/claude/vault-new/09-Prototypes/north-star-v2/Review-B.md` and its sheets; captures, blind 4-ups and gut notes in `/home/claude/north-star/review-b/`.
- Rules and scorecard: `/home/claude/north-star/rules-ns.md`, `/home/claude/vault-new/01-Principles/North-Star-Mode.md`. The board: `/home/claude/vault-new/05-References/external/`. Copy: `04-Surfaces/Landing-Copy-Deck.md`. Approved assets: `08-Assets/Approved-Assets.md` and `assets/`.
Load the `anthropic-skills:frontend-design` skill.

## Apply the reviewer's ranked changes, with these notes
1. **How-it-works collisions 1024–1320:** overlays stay inside their tiles, never over prices or buttons; the request tile grows; stack "Follow it to done" below 1280. Check every width from 1024 to 1440 in 40px steps.
2. **Footer scene to Pinverst richness:** build a richer dusk-to-night scene by compositing approved imagery (`assets/generated/night-sky-eastside-v2-21x9.webp` has ridges and water; the round-4 dusk photos have warm window light) into a processed webp, graded in the mark's violets. No CSS gradient overlays or glows. Fix 390 (placeholder cut off, tighten).
3. **Warm the photos** with real colour grades in processed copies (blue-hour shadows, warm interior light), especially the hero and the people band. Keep the homeowner-on-her-phone hero concept unless an approved asset is clearly better.
4. **Break the black run:** make Services or the FAQ a light section.
5. **Trust band:** all three promises from the copy deck as points (the 72px head can stay); cut the dead space; add one more real product chip. No decorative "brand drawing" over photos (that reads as a tell for us).
6. **768 hero:** photo inside the violet field, disclaimer off the photo, contrast passes.
7. **People band:** keep the heading "Real jobs, done by local businesses." (the founder's explicit decision); trim the dead black; add a product card on the truck photo.
8. **Thin the hero copy column:** disclaimer to a small caption; the location as a compact line near the headline (Uber's "Seattle, US").
9. **Mobile:** fade the chip row's edge; keep a "Get a quote" action on every service card.
Keep the headline "Your to-do list, handled." (locked).

Then compare every section against its board shot at full resolution at 390, 768, 1024, 1280 and 1440, and iterate. Hygiene: scanner 0, contrast on rendered pixels at all those widths, 44px targets, focus, reduced motion, no horizontal scroll.

## Deliver
`/home/claude/vault-new/09-Prototypes/north-star-v2/c/`: `index.html`, `first-1440.webp`, `first-390.webp` (2x), `full-1440.webp`, `full-390.webp`, plus processed images (webp, under 300 KB each, at most 5). Report concisely: changes per item, honest gut and E1–E8, what's still weakest.
