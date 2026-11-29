# HustleXP landing north star, round 2: independent review brief

You are the reviewer for round 2. You did not build this page. The designer self-scored 22/22 again; the round 1 review scored 9.1 (20/22); your job is to find what still stands between this page and a true 10, strictly and concretely. Do NOT modify any git repo, push, publish or spend money. Do not edit the page or any existing vault note.

Page: `/home/claude/vault-new/09-Prototypes/north-star/r2/index.html`. Serve the vault into Playwright with request routing (see `/home/claude/north-star/work-r2/` scripts or `work-a/vault_route.py`); a local http.server may be refused.
Context to read: `/home/claude/north-star/brief-r0.md` and `brief-r1.md` (what was asked), `09-Prototypes/north-star/Round-1-Review.md` (the previous review and its fix list: check each fix landed; the designer disagreed with fix 5 and explains why in the page notes), and in `/home/claude/vault-new/`: `01-Principles/Brand-from-the-Mark.md`, `01-Principles/Quality-Scorecard.md` (checks, anchors, tie-break rules, Gates), `01-Principles/AI-Slop-Tells.md`, `01-Principles/Voice-in-UI.md`, `DESIGN.md`, `04-Surfaces/Landing-Page.md`, `04-Surfaces/Landing-Copy-Deck.md`, `05-References/Landing-References.md` and its images.

## Do
1. Capture at 390×844 (2x), 768, 1024, 1280 and 1440×900: full pages, first screens, the strike at 0 / 0.8 / 1.6 / 2.5 s and finished, after a click into the composer, after typing a custom task, and under `prefers-reduced-motion`. Keep captures in `/home/claude/north-star/review-r2/`.
2. Score all 11 checks per section, phone and desktop, using the anchors and tie-break rules. Measure: contrast on rendered pixels, gaps against the scale, violet and lavender per screen, the scanner (`node /home/claude/scan/avoid-ai-design/scripts/detect.mjs <file>`), keyboard order, targets, reduced motion.
3. Side-by-side sheets of every section against its two best references at the same width. Look for what a senior designer at Uber, Linear or Stripe would still change: optical alignment, rhythm, line breaks, anything slightly too loud, repeated messages, small text that feels like an afterthought.
4. Copy as a whole: read the page top to bottom as a visitor. Flag any message said twice (e.g. "Nothing is booked until you approve it." appears near the composer and in the trust band), anything vague, anything a competitor could say. Run it past the Voice-in-UI note and the copywriting skill's AI-tell list.
5. Gate A, the logo swap test: one honest paragraph.
6. Conversion: on a phone, how many seconds and scrolls to the first keystroke, and what might make a visitor hesitate.
7. Answer the designer's open points with a recommendation each: (a) the hero photo inset at 1280+ (photo starts 156px in, cleaner's back meets the frame's right edge at 1440) vs the counter edge near the card line at 1024; (b) "scope, time and price" said in both trust promise 1 and how-it-works step 2; (c) one destination with three labels ("Post a task" nav, "Describe your task" hero, "Get a task done" footer); (d) the area line three times; (e) only the trust band's titles above the fold at 1440×900.
8. Also state plainly: is this page ready to be approved as the north star, and what (if anything) must change first? Separate "must fix before approval" from "nice to have".

## Deliver (vault, exactly these files)
- `09-Prototypes/north-star/Round-2-Review.md` (frontmatter `tags: [hustlexp, design, prototype, landing, review]`): verdict; score table (11 checks, phone and desktop, lowest section named, total /22 and /10); what landed from the round 0 fix list; the copy read-through; logo swap; conversion; answers to the open questions; and a ranked fix list for round 3 (most score-moving first, each with section, width and the concrete change). Embed images with `![[file.webp]]`.
- At most three side-by-side sheets: `r2-compare-hero.webp`, `r2-compare-sections.webp` (the other sections vs references, phone and desktop), `r2-strike.webp` (the strike sequence). WebP q80, each under 600 KB.
No other files in the vault. Final message: verdict, score table, the ranked fix list.
