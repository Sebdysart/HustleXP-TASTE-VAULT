# HustleXP landing: round J (close the blind-judge gaps)

A blind judge scored round I against 100 reference sections on craft alone: HustleXP 6.33, references 7.23 (marketplaces Thumbtack/Uber/Airtasker 7.0–7.2, fintech Stripe/Ramp/Mercury/Wise 7.7–8.0). Read `/home/claude/north-star/judge-i/verdict.md` and the per-image reasons in `scores.tsv`; the HX captures are in `judge-i/capture/`. Four sections give the page away: people/video band (5.5 vs 7.7), Nextdoor (5.0 vs 6.7), services (5.5 vs 6.6), hero collage (6.0 vs 7.2); How it works trails too (6.5 vs 8.1), and phone is weaker than desktop everywhere.

**Execute the judge's 10 changes, with these overrides (founder decisions and rules win over the judge):**
1. **Hero.** The live AI intake demo stays in the hero; it is the founder's core requirement. Fix the clutter instead: one composed object. The gutter video (about 560×640) plus ONE card overlapping its lower-left. That card is the demo: it plays the chat, then the same card transitions into the quote (chat compresses to the request row at the top, quote body slides in under it, "Quote reviewed" lands, then "Quote chosen"). The quote state is the resting state and its total is at 48px Archivo. Keep the card inside the section. Remove or thin the purple slab (a thin violet frame or a violet field behind the video only, your call by eye). Phone hero to about 1100px: one chip row (scrolls horizontally if needed, with a visible edge fade done by mask, not a gradient fill on content), offer line kept, area line moves to the footer/fine print.
2. **Nextdoor.** Not a carousel of identical cards. Fill the left column (big "29" in Archivo, "recommendations on Nextdoor", the neighborhoods named in the posts: Union Hill, Tam O'Shanter West). No Nextdoor logo or green (rule). Show the HustleXP business row once (section level), not per card. Tags: keep them, but only once per post, smaller and quieter. Dennis's two posts become one card as a thread (two dated entries) so no reviewer appears twice as separate cards. Phone: horizontal snap carousel of about 300px cards with a visible next-card peek.
3. **People band.** Main clip full container width, about 600px tall; inset 320×400 inside the frame, 32px from bottom-right; move the proof pill off the subject. Phone: drop the inset.
4. **Services.** Figures about 220px, same x anchor and crop for every figure, a subtle top light from the card surface (no glow). Phone: 96px figures, one-line labels.
5. **How it works.** Two distinct surface values (step card vs UI card) plus one shadow; numerals 48px Archivo; centre step 2's quote; fill step 3's empty panel. Phone: no card-in-card, UI directly on canvas.
6. **Trust** pill sublines 13px; consistent inset on the photo side.
7. **Business slab.** No gradient (banned). Fill the empty lower-left with the 3 steps a business takes (from the deck; if not in the deck, use the existing business copy and list new strings).
8. **FAQ support card** body 16px `--ink-muted`.

## Start from
Round I: `/home/claude/vault-new/09-Prototypes/north-star-v2/i/`, source `/home/claude/north-star/work-full-i/`. Copy to `work-full-j/`, build to `north-star-v2/j/`. Rules `/home/claude/north-star/rules-ns.md`; deck `/home/claude/vault-new/04-Surfaces/Landing-Copy-Deck.md`. Keep: no orb in the chat header, no visible pause buttons, Nextdoor quotes verbatim with the "…" cuts, `NEXTDOOR_URL` constant. Load the `anthropic-skills:frontend-design` skill.

## Check and deliver
Re-run the judge's capture script (`/home/claude/north-star/judge-i/capture.py`, capture from the vault root so assets resolve) on your build and compare your sections with the judge's top-scored reference in each section, side by side, before stopping. Hygiene at 390/768/1024/1280/1440 as in round I (scanner 0, rendered contrast 0 fails, 44px, focus, reduced motion, no h-scroll, overlap 0, console clean, weight). Deliver the same file set in `j/`. Report concisely: per item done/changed/skipped, phone hero height, weakest section.

Hard rules: no git, no publishing, no spending; write only in `work-full-j/` and `north-star-v2/j/`.
