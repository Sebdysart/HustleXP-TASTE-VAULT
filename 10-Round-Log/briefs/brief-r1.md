# HustleXP landing north star, round 1: build the chosen direction

Sebastian picked the combination the independent reviewer recommended: **A's strike inside C's framed photo stage, with B's simpler how-it-works columns.** You build round 1: the full landing page at phone and desktop. A separate reviewer will score it afterwards. Target: 22/22 on the Quality Scorecard, every section, phone and desktop.

Hard rules: vault files only. Do NOT modify any git repo, push, deploy, publish artifacts, or spend money. Do not edit existing vault notes, tree.json, index.html, or the round 0 folders. Starting a local `python3 -m http.server` may be refused: serve the vault into Playwright with request routing as in `/home/claude/north-star/work-a/vault_route.py` or `work-c/shoot.py`.

## Read first
1. `/home/claude/north-star/brief-r0.md`: the round 0 brief. **Every rule in it still applies** (product facts, reading list, assets, constraints, motion, accessibility, bookshelf story, links, the four-file delivery).
2. `/home/claude/vault-new/09-Prototypes/north-star/Round-0-Review.md`: the review, the scores and the **ranked fix list**. Every fix applies to your page unless it's specific to a direction you're not using.
3. The three round 0 pages and the designers' notes: `09-Prototypes/north-star/r0-a/index.html` (your base), `r0-c/index.html` (the hero frame, trust band, photo handling), `r0-b/index.html` (how it works columns). Working files and reports: `/home/claude/north-star/work-a/`, `work-b/`, `work-c/`, review captures in `/home/claude/north-star/review-r0/`.
4. `01-Principles/Brand-from-the-Mark.md` again, before you start and before you finish.

## The combination, concretely
- **Hero (1024 and up):** one rounded frame like C's: the dusk cleaner photo fills it, its dark left half holds the headline, the promise, A's composer, and A's request card that fills in once and lights lavender. The trust band (service-area line + the three promises) is attached to the frame's bottom edge as in C. No 2×2 grid, no box-in-box: the composer and card sit directly on the photo's dark area, and every text passes contrast on rendered pixels without a gradient wash. Remove the empty band above the headline.
- **Hero (390):** A's phone order wins: headline, promise, composer with the area line, then the card right under the composer, all on the 390×844 first screen; the photo follows as a framed crop that keeps the cleaner in frame. The composer must start no lower than about 300px from the top (A was 270, C was 542).
- **The strike:** plays once, about 2.5 s total (shorten from 4 s), on the Motion scale; the leftover example text sits in the placeholder colour so it can't pass for the visitor's own words; clicking or typing stops it; reduced motion shows the finished lit card. Decide whether the card title says "Assemble a bookshelf" (A's choice, matches the typed sentence) or "Assemble a 6 ft bookshelf"; explain the choice in your report.
- **How it works:** B's unframed columns at 1280 and up (no nested step frames, no empty bottoms); the kit's accordion on phones so one step shows at a time (target about 900px tall, down from 2,211); keep the v3 crops (intake, quote, proof).
- **Footer:** fix the reviewer's items (merge the one-link Support column, 44px minimum link width, crop the night strip to 3:1 on phones so the play button sits on sky).
- **Everything else** from A, with the reviewer's fixes.

## Make it a 10
After it works, do three full critique passes before you report. In each pass, put every section next to its references in `05-References/landing/` at the same width and ask: what would a senior designer at Uber or Linear change here? Typical things that separate an 8.6 from a 10: optical alignment (text edges lining up across sections), consistent vertical rhythm, headline line breaks that read well at every width, nothing slightly too big or too loud, the same corner radius family everywhere, captions and small text that don't feel like an afterthought. Write down what you changed in each pass.

## Deliver
Folder `/home/claude/vault-new/09-Prototypes/north-star/r1/` with exactly `index.html`, `full-1440.webp`, `first-390.webp` (2x), `full-390.webp`. Working files in `/home/claude/north-star/work-r1/`.
Report (concise): what you built, the three critique passes, self-scores per check with the lowest section named, the logo swap paragraph, scanner result, contrast minimum, NEW COPY, and open questions.
