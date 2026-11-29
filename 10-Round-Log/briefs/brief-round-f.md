# HustleXP landing: round F (code-side fixes from critique loop 2)

Round E is rated 6.0 (blind) and 6.5 (teardown); the founder rated round D 5.5. Both critics agree code alone can reach about 7.5; the rest needs founder decisions (being asked in parallel). Do every code-side fix now. Direction stays: dark page, violet from the crystal logo, the AI demo in the hero, product UI over people photos.

Hard rules: do NOT modify any git repo, push, publish or spend money. Write only in `/home/claude/vault-new/09-Prototypes/north-star-v2/f/` and `/home/claude/north-star/work-full-f/`. Don't edit existing vault files or other round folders. Serve files into Playwright via request routing.

## Read
- Round E: `/home/claude/vault-new/09-Prototypes/north-star-v2/e/` (index.html, system.md); source and scripts in `/home/claude/north-star/work-full-e/`. Copy and continue.
- Both critiques in full: `/home/claude/north-star/critique-e/teardown.md` (+ teardown-shots, scripts) and `/home/claude/north-star/critique-e/impression.md` (+ impression-shots).
- The board `/home/claude/vault-new/05-References/external/`; `/home/claude/north-star/rules-ns.md`; `04-Surfaces/Landing-Copy-Deck.md`.
Load the `anthropic-skills:frontend-design` skill.

## Do (all of the teardown's ten and the impression's code list, with these constraints)
1. **Hero:** fixed-height quote sheet from the first frame (crossfade content, no height animation); the page's own 4-step lifecycle (Describe · Quote · Approve · Done) instead of "N of 7"; "Behind the scenes" never empty; end on a confident chosen state; real geometry (chat aligned to the H1 top and copy bottom, overlaps exactly 24px, stage ≤780px so the trust row shows above 900px); nav CTA visible at load (no hole); left column trimmed (disclaimer to a small footnote); the photo fills the violet frame more.
2. **Quote cards with identity:** a monogram avatar, a business-role name, a meta line of TRUE facts only ("Insured · Quote reviewed by HustleXP"; NO ratings, job counts or other invented numbers), a one-line scope and a Timing row, in the hero too, so the trust claim (scope, time and price) is visible.
3. **Trust strip:** rebuild it as a composition, not three icon rows: e.g. a warm-graded photo split with three proof chips that are real product states ("Quote reviewed", "Insured business", "Pay after you approve"), staying in the dark system (no white section; a warm photo and the card ladder carry it).
4. **Remove dead buttons:** illustration buttons are not violet primaries (secondary style or plain labels). One working violet button per screen.
5. **How it works:** render the UI like screenshots (≈0.85 scale over a field), varied tile widths, tiles sized to content, a soft fade instead of hard crops, the proof card ending on "Confirm complete"; mobile chat fades instead of clipping.
6. **Business card:** shows the scoping it sells ("Scoped by HustleXP" + the three facts); the inert action demoted; "Register your business" the only primary; even photo inset; mobile crop shows hands and phone.
7. **Imagery:** normalise contrast and saturation across all photos (grade.py), upscale/sharpen where soft if you can do it cleanly; mobile crops that keep faces and phones.
8. **Real jobs band:** captions per photo (job + city, e.g. "Pressure washing · Kirkland"), one proof chip on the painter, warmer grade. Keep the heading (founder's call pending).
9. **Services:** figures with air (no clipping at 390), even visual weight, a corner arrow instead of six "Get a quote" links, chevron on mobile, cards ~60px shorter.
10. **Type and copy:** H1 back to the token size (88), one grammar for section heads, fix every widow, remove "continue to the details", captions don't repeat titles, define "Reviewed" once (FAQ), FAQ left column gets a support card. Mobile hero: chips directly under the input, photo crop with face and phone, no shadow on the quote card inside the chat, same input layout as the footer.
11. **Footer:** keep it (best section); mobile input clear of the lake lights.
Still banned: invented ratings/counts/reviews, glows, gradient fills, glass, sparkles, decorative doodles over photos (pending founder), light/white sections.

## Loop and deliver
Build → capture → compare with the board and round E → fix, at 390/768/1024/1280/1440. Hygiene: scanner 0, rendered contrast, 44px, focus, reduced motion, no horizontal scroll, overlap checker 0, variant counts no worse than E.
Deliver in `f/`: `index.html`, `first-1440.webp`, `first-390.webp` (2x), `full-1440.webp`, `full-390.webp`, processed images (≤300 KB, ≤6), `system.md`. Report: what changed per item, variant counts, heights, honest gut score, weakest section.
