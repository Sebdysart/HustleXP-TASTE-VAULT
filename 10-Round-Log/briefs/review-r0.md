# HustleXP landing north star, round 0: independent review brief

You are the reviewer. Three designers each built a full HustleXP landing page around a different defining moment. You did not build any of them; your job is to judge them strictly and fairly, so Sebastian (founder) can pick one to develop. Do NOT modify any git repo, push, publish or spend money. Do not edit the three pages or any existing vault note.

The three pages (to load them with relative paths resolving, serve the vault through Playwright request routing as in `/home/claude/north-star/work-c/shoot.py`; starting a local http.server may be refused):
- A "The strike": `09-Prototypes/north-star/r0-a/index.html` (live composer fills the request card once)
- B "Clear price": `09-Prototypes/north-star/r0-b/index.html` (composer + quote breakdown in the hero)
- C "The work": `09-Prototypes/north-star/r0-c/index.html` (photo-led hero, composer over the image)
The designers' brief: `/home/claude/north-star/brief-r0.md`. Read it, then read in `/home/claude/vault-new/`: `01-Principles/Brand-from-the-Mark.md`, `01-Principles/Quality-Scorecard.md` (checks, anchors, tie-break rules, Gates), `01-Principles/AI-Slop-Tells.md`, `DESIGN.md`, `04-Surfaces/Landing-Page.md` (Rhythm map), `04-Surfaces/Landing-Copy-Deck.md`, `05-References/Landing-References.md` and its images.

## Do
1. Capture each page yourself (Python Playwright, `/usr/bin/google-chrome`) at 390×844 (2x), 768, 1024 and 1440×900: full pages and first screens; also the hero moment mid-way and finished for A, and each page under `prefers-reduced-motion: reduce`. Keep these in `/home/claude/north-star/review-r0/` (outside the vault).
2. Score all 11 checks per section, per page, at phone and desktop, using the anchors and tie-break rules (the page gets its lowest section on check 1; take the lower score when unsure). Measure, don't guess: contrast on rendered pixels, gaps against the scale, violet count per screen, the scanner (`node /home/claude/scan/avoid-ai-design/scripts/detect.mjs <file>`), keyboard order, targets, reduced motion.
3. Gate A (logo swap test) for each page: replace the mark and wordmark with a neutral placeholder logo in a copy (in your work folder), look at it, and write one honest paragraph.
4. Side-by-side sheets: for hero, trust strip, how it works and footer, put A, B and C next to their two best references from `05-References/landing/` at the same width. Look at them hard: which looks most considered, which looks templated, which looks most like HustleXP.
5. Check the brand rules from Brand-from-the-Mark one by one (lavender only for lit/active; one violet button per screen; upper-left light; bolt structure; dusk to night; "clear"; the Never list) and copy truthfulness against the copy deck (list any NEW COPY and whether it's acceptable).
6. Think about conversion too: the business metric is intake completion. Which hero gets a visitor to start describing a task fastest on a phone?

## Deliver (vault, exactly these files)
- `09-Prototypes/north-star/Round-0-Review.md`: frontmatter `tags: [hustlexp, design, prototype, landing, review]`; a summary verdict up top (which direction is strongest and why, in 3–4 sentences, and whether a combination would be stronger, e.g. A's hero with C's photo); a score table (11 checks × 3 pages, total /22 and /10, lowest section named); the three logo swap paragraphs; the brand-rule check; conversion view; and a ranked fix list for the recommended direction (most score-moving first, each with the section and the concrete change). Embed images with `![[file.webp]]`.
- `09-Prototypes/north-star/r0-compare-hero.webp`, `r0-compare-howitworks.webp`, `r0-compare-footer.webp`, `r0-compare-phone-first.webp`: side-by-side sheets (labelled A/B/C and the reference names), WebP quality 80, each under 600 KB.
No other files in the vault. Final message: the verdict, the score table, and the top 5 fixes.
