# Blind judge: landing-page sections

You are a senior product designer judging craft. You will rate section screenshots from several marketing sites on one scale. You are not told who made which, and you should not try to find out; judge only what is on screen.

## Setup (do this with a script, then judge the output only)
1. Capture sections from `/home/claude/vault-new/09-Prototypes/north-star-v2/o/index.html` at 1440 and 390 with Playwright (Chrome at /usr/bin/google-chrome, request routing to serve files, `?poster` freezes motion): nav+hero, services, how it works, people/video band, trust, Nextdoor/reviews, businesses, FAQ, footer.
2. Take the matching reference images in `/home/claude/vault-new/05-References/landing/` (`ref-<section>-<site>-1440.webp` and `-500.webp`) and `/home/claude/vault-new/05-References/external/`.
3. Write a script that copies every image into `/home/claude/north-star/judge-o/pool/` under a random ID (keep the mapping in `/home/claude/north-star/judge-o/key.json`, and do not open it until scoring is written).
4. Judge the pool by section type, viewing images in random order.

## Score each image 1–10 on
Composition and hierarchy, type craft, depth and surface, how product UI is drawn, image quality, polish of details (alignment, spacing rhythm, edges), and phone execution where shown. Write one line of reasons per image. Use the full range: a 10 is a best-in-class shipped page.

## Then
Open the key and write `/home/claude/north-star/judge-o/verdict.md`:
- A table: section | site | score, for every image.
- For the HustleXP page (`north-star-v2/o`): its average against the reference average per section, and whether it is distinguishable as the weaker page on craft alone.
- The 10 specific changes that would most raise its weakest scores, concrete (sizes, layouts, assets), ranked.
- What cannot be fixed with code (assets, real photography, brand) and how much it costs in points.
Under 1,000 words. Write only in `/home/claude/north-star/judge-o/`. No git, no publishing, no spending.

Note: capture from the vault root (`/home/claude/vault-new/`) so `../../../assets` resolves; a previous run that served only the page folder broke the character images and fonts. Sticky columns: capture sections in a tall viewport or scroll-stitch so sticky content shows where a visitor would see it. Also report the previous judge's HX section scores for comparison (in `/home/claude/north-star/judge-n/verdict.md`), but read that file only after writing your own scores.

Section list for this round: nav+hero, services, how it works, trust, Nextdoor quote, people/video montage band (capture a poster frame), businesses, FAQ, footer. The page now uses Geist display type and dashboard-style textures; judge craft only.

This build has a preview-only switch; capture with `?poster` (it hides the switch and shows the default variants Nextdoor B, header B). Sections now also include the Nextdoor recommendation cards and three stills under the montage; capture the montage band with its stills.

Round O changes the section list: there is no separate How it works section any more (its steps live inside the hero demo card, which has a four-stage stepper: capture the card at its resting stage and also at the Done stage via the stepper, as two hero images), and Nextdoor is merged into the trust section as a proof row (score it under trust; for the "reviews" category, use the trust capture's proof row crop). Default variant only (Merged). For page-level comparison, note the page is now ~23% shorter.
