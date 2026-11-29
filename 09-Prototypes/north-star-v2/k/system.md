# Round K system: round J with the second blind judge's 10 fixes (judge-j/verdict.md)

Source: `/home/claude/north-star/work-full-k/` (`src.html`, `style.css`, `demo.js`, `build.py`; checks `contrast.py`, `tgt.py`, `collide.py`, `a11y.py`, `weight.py`, `secs.py`, `probe_k.py`; the judge's own capture script copied to `work-full-k/judge/capture.py` (writes into `work-full-k/judge/`); side-by-sides round J | round K | the judge's top reference in `work-full-k/side/side-*.webp`; the hero frame test in `work-full-k/shots/frame-cmp.png`). Everything not listed is round J's.

## System
- **One section top padding:** `--sec` 96 desktop, 64 below 960, on every section (services, how, people, Nextdoor, business, FAQ, footer). The hero keeps 40 under its card and trust takes `--sec - 40`, so the hero-to-trust gap is the same 96. `--sec-l` and `--sec-s` are gone.

## Hero
- Desktop: the clip has a 1px `--line-strong` edge (no violet frame). Tried both by eye at 1440 against Uber and Airtasker: the hairline reads calmer and lets the card be the object; `.frame-violet` on `#stage` restores J's frame for comparison only.
- Chips: grid, never an uneven wrap. One row of four where `.examples` is 548+ wide (1380+), a deliberate 2 x 2 below that; "Try the demo" always on its own line. Chip padding 14. Stage 744 at 1440 (was 760).
- The card ends 40 above the section edge (hero padding-bottom 40).
- Phone: the clip 280 tall, the card overlaps only its bottom 64. Phone hero ends at 1199 (J 1139).

## Sections
- **How it works:** step card `#110F16` (L* 4.4), UI card `#312A3D` (L* 18.8): a 14-point L* step (J 9.9), the UI card with the lift shadow and a 16% hairline. Numerals 64 Archivo (44 on phones, beside the title in a 40 column). Step 1's chat spans the tile; step 2's quote spans its tile and sits on its foot (amount 56), so neither has a dead band. Step 3's copy top-aligned.
- **People band:** inset 48 from the frame's bottom-right; "Proof photos sent" centred on the inset's top edge, half over it. Phone: the 320 frame keeps its round foot, then two 120 thumbnails (the paint and the shelf clips' posters) in a row under it; 180 tall at 600-959.
- **Nextdoor:** the business row 32 under the subline (no auto gap). Initials avatars "JF" / "DW", 40, each its own violet tint; the neighbors' words on a 2px violet rule (annotated K4: a quote rule, not a card edge).
- **Trust:** "Insured business" moves to the top right, 24 in (stacks under "Quote reviewed" at 960-1199 where the photo is narrow). Phone: photo 240, one chip.
- **Services:** a bento with a lead. 1200+: Furniture assembly spans two columns in a 288 first row (figure at the art's native 320); "More services" closes the grid as the matching wide tile, its six links in two even rows of three. Below 1200: the lead and Drywall repair span both columns; "More services" stays the chip row under the grid.
- **Business:** the photo bleeds to the panel's top, right and bottom edges; the steps sit 56 under the button (no void); steps column 272 so it clears the request card. Phone: the photo has the copy's 20 gutter.
- **Footer:** scene 500 (was 560) on desktop, 360 (was 460) on phones with the lake framed higher; Company is one list on phones; Businesses has three links.

## New strings (not in the deck)
- Footer, Businesses: "How it works" → `#business`.
- People band phone thumbnails (alt text, from the clips' existing labels): "A painter rolls paint onto a living room wall above a covered sofa", "A man drills a shelf bracket into a living room wall"; list name "More jobs".
- Nextdoor avatars: "JF", "DW" (initials of the names already shown).
