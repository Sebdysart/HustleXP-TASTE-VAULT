# HustleXP landing (north-star mode): round D, one dark system

The founder rated round C 6/10: "I see the vibe and the UI is getting cleaner, just not at reference board caliber, and the UI doesn't cleanly blend together. Dark mode would go better with the logo." He's right on both. Round C zebra-stripes the page (violet, lilac, white, white, dark, dark, violet, dark, violet) and mixes three card languages (white floating cards, dark product cards, lilac tiles), so it reads as eight separate designs. Round D makes it ONE dark system that belongs to the crystal logo, while keeping the richness that took us from 4 to 6.

Hard rules: do NOT modify any git repo, push, publish or spend money. Write only in `/home/claude/vault-new/09-Prototypes/north-star-v2/d/` and `/home/claude/north-star/work-full-d/`. Don't edit existing vault files or the a/b/c folders. Serve files into Playwright via request routing; a local http.server may be refused.

## Start from
- Round C: `/home/claude/vault-new/09-Prototypes/north-star-v2/c/index.html` + its processed images; source and scripts in `/home/claude/north-star/work-full-c/` (src.html, demo.js, build.py, grade.py, make_scene.py, collide.py, contrast.py, a11y.py, first.py, full.py...). Copy into your work folder and continue.
- Reviews: `/home/claude/vault-new/09-Prototypes/north-star-v2/Review-A.md`, `Review-B.md`.
- `/home/claude/vault-new/01-Principles/Brand-from-the-Mark.md` (the mark's faces: deep `#3701E1`, middle `#7B1AFB`, lit edges `#E6B7FA`; canvas `#07060B` is the deep face at 3%), `/home/claude/north-star/rules-ns.md`, `01-Principles/North-Star-Mode.md`.
- The board: `/home/claude/vault-new/05-References/external/`. For a dark system, study hardest: `pin7-webflow-agency-dark-bento.jpg` (dark tiles, one colour tile, real UI bleeding off tiles), `uber-home-ride-form.png` and `uber-explore-service-cards.png` (black page, cards one step lighter, photos as the colour), `moov-mega-menu.png`. Keep Airtasker's layering idea (person + floating product states) and DoorDash's split, translated into dark.
Load the `anthropic-skills:frontend-design` skill.

## The system (write it down in your work folder first, then apply it everywhere)
1. **One canvas, all the way down:** `#07060B`. No white, lilac or light sections anywhere.
2. **A surface ladder from the crystal's deep face:** e.g. canvas `#07060B` → section/inset `#0D0B14` → card `#15121B` → raised `#1E1A28` → border `rgba(255,255,255,.08)` / strong `.14`. Every card on the page uses this ladder, including the floating product states (no white cards). One elevation token for floating things.
3. **Violet as light and as one or two inset fields, not stripes:** the hero sits on the dark canvas with violet entering through (a) one large rounded inset violet panel (pin7's colour tile / Airtasker's inset blue field, inside the page margin, not full-bleed), (b) violet-graded photography, (c) the product UI's own violet (customer bubbles, progress, the one primary button). At most two violet fields on the whole page (e.g. the hero stage panel and the business split panel), both rounded and inset, the same violet. Pick the violet that matches the mark's middle face and passes AA with white text.
4. **One radius family** (e.g. 12 controls, 20 cards, 28 panels), one border weight, one shadow, one type scale (106 display, 64–72 section heads with muted second line, 24 titles, 18 body, 15 product UI, 13 captions). One icon style. One chip style.
5. **Sections flow into each other:** no hard colour cuts. Rhythm comes from composition and scale changes, not background swaps. The page reads dusk to night: warmer violet light near the top, deepest night at the footer scene.
6. **Photography carries the colour:** keep the warm grades from round C; make sure every photo sits in the same frame language (same radius, same border) and its shadows lean into the canvas so photos don't look pasted on.
7. **Services:** the 3D characters on dark cards one step lighter than the canvas, lit from the upper left, consistent size, Uber-style. Check whether they now sit better on dark.
8. **Keep:** the AI intake demo (script, pacing, pause/replay, take-over, reduced motion, hand-off), the hero input pill, the how-it-works bento (round C's collision fixes), the people band, the business split, the two-column FAQ, the footer dusk scene with the closing input (now framed on the dark canvas, not on violet), the headline "Your to-do list, handled." (locked), "Real jobs, done by local businesses." (the founder's decision), all copy-deck strings.
9. Still banned: gradient fills on buttons/cards/text, glows, glass, sparkles, caps eyebrows, accented headline words, invented numbers/ratings, generated people presented as real.

## Work loop
After the system pass, look at the whole page as one 1440 thumbnail next to pin7 and the Uber shots: it must read as one designed thing with no stripes and no odd card out. Then section by section at full resolution against its board shot at 390 and 1440. Hygiene at 390/768/1024/1280/1440: scanner 0, contrast on rendered pixels, 44px targets, focus, reduced motion, no horizontal scroll, collide.py 0.

## Deliver
`/home/claude/vault-new/09-Prototypes/north-star-v2/d/`: `index.html`, `first-1440.webp`, `first-390.webp` (2x), `full-1440.webp`, `full-390.webp`, processed images (webp, under 300 KB each, at most 6), plus `system.md` (the tokens you used, one page). Report concisely: the system, what changed per section, honest gut score and the weakest section.
