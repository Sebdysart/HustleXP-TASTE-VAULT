# HustleXP landing north star, round 0: shared brief

You are one of three designers building a full HustleXP landing page in parallel. Each of you explores a different **defining moment** (your direction is given in your task message); everything else is shared. A separate reviewer will score all three side by side against real reference sites, and Sebastian (founder) picks one to develop. The bar: as polished and trustworthy as Uber, DoorDash and Moov, with zero AI-generated tells, and unmistakably HustleXP.

Hard rules: vault files only. Do NOT modify any git repo, push, deploy, publish artifacts, or spend money. Do not edit any existing vault note, tree.json or index.html.

## The product (facts; never invent others)
HustleXP is a local-services marketplace on Washington's Eastside. A customer describes a job in plain words; HustleXP's intake turns it into a clear request; verified local businesses (every one shows proof of insurance) quote it; HustleXP reviews each quote before the customer sees it; the customer approves and pays at checkout; the business does the work and sends proof; the customer confirms completion. Providers are businesses only. Customer copy says "HustleXP platform fee", never "payout", and never states the fee percentage.

## Read first, in this order (all in /home/claude/vault-new/)
1. `01-Principles/Brand-from-the-Mark.md`: **the most important note.** The page is the crystal; it never shows the crystal. Lavender `#B69CFF` means lit = active or ready, nothing else. One violet button per screen. Upper-left light. Bolt structure (top blade: you ask; crossbar: the quote; bottom blade: it gets done). Dusk to night. "Clear" as the brand word. The Never list.
2. `DESIGN.md` (the contract), `01-Principles/Taste-Principles.md` (incl. Rejected directions), `01-Principles/AI-Slop-Tells.md`, `01-Principles/Voice-in-UI.md`.
3. `01-Principles/Quality-Scorecard.md`: the 11 checks, the anchors and Gates for 10/10. You'll be scored on this.
4. `04-Surfaces/Landing-Page.md` (sections, **Rhythm map**, page rules, decided items) and `04-Surfaces/Landing-Copy-Deck.md`: **use these strings exactly**; if you need a string that isn't there, write it in the same voice and list it in your report as NEW COPY.
5. `02-Tokens/` (Color, Type, Shape-and-Depth, Layout-and-Spacing incl. Code reconciliation, Motion, tokens.css incl. the `--hx-v3-*` block). Every value comes from here.
6. `03-Components/Landing-Kit.md` + `09-Prototypes/kit/landing-kit.html`: the approved components. **Reuse them** (copy markup and CSS) rather than redesigning them; you may adjust composition, scale and placement.
7. `05-References/Product-States-v3.md` + `09-Prototypes/product-states-v3/states.html`: the real product states, restyled. Use these for any product UI on the page.
8. `05-References/Landing-References.md` and its images in `05-References/landing/` (desktop `-1440`, phone `-500`). Know what to take and what to leave.
9. `08-Assets/Approved-Assets.md`: only approved assets.
Load the `anthropic-skills:frontend-design` skill before designing.

## Assets available locally (use relative paths from your page)
- Mark: `assets/hustlexp-mark.png` (nav and footer only; max twice on the page). Wordmark: "HustleXP" in Manrope 800.
- Font: `assets/fonts/manrope-variable.ttf` (@font-face it).
- Hero photos (dusk, dark left side, warm practical light): `assets/round-4/B/r4-B-hero-cleaner-v1.webp`, `assets/round-4/B/r4-B-hero-painter-v1.webp`.
- Other approved photo: `assets/generated/scene-driveway-handoff-v1-16x9.webp` (overcast; provider and customer with a clipboard).
- 3D characters: `assets/characters/01-mover.webp`, `03-cleaner`, `04-landscaper`, `05-assembler`, `07-painter`, `08-renovator`.
- Montage ("The work"): `assets/footer-montage/footer-montage-v6.mp4` + `.webm` + `footer-montage-v6-poster.webp` (3:1, 15 s).
- Footer night sky: `assets/footer-night/night-sky-4x1.mp4` + `.webm` + `night-sky-4x1-poster.webp` (4:1, 10 s loop).
- Proof photo: `09-Prototypes/product-states-v3/proof-bookshelf.webp` (generated, approved for the proof state).
Generated people: never named, quoted, rated or captioned as real providers or customers.

## What to build
Your folder: `/home/claude/vault-new/09-Prototypes/north-star/r0-<letter>/` (given in your task). Deliver exactly:
- `index.html`: one self-contained static page (inline CSS; small inline JS only for the hero moment, the how-it-works interaction, FAQ disclosure and video controls; no external network). Link `../../../02-Tokens/tokens.css`. The full landing page, all eight sections from the Rhythm map in order: nav, hero, trust strip, services, how it works, the work (montage, heading "Real jobs, done by local businesses."), for businesses, FAQ, footer (framed card with the night-sky strip + link block + legal row). Responsive: designed at 390 and 1440, sane at 768 and 1024.
- `full-1440.webp`, `first-390.webp` (390×844 first screen at 2x) and `full-390.webp` (full page at 390, 1x is fine): screenshots, WebP quality 80. **No other files in the vault folder.** Keep working screenshots, crops and drafts in `/home/claude/north-star/work-<letter>/`.

Constraints:
- Background: flat `#07060B` canvas. Martin decides page backgrounds later; don't add shaders, gradients, glows, beams or textures.
- One violet (`#7C3AED`) button visible per screen at any scroll position. Product-state buttons inside illustrations use the secondary style.
- Lavender only for lit/active/ready states.
- All motion: on the Motion scale (120/200/320 ms, `cubic-bezier(0.2,0,0,1)`), nothing loops except the two muted videos (which pause offscreen and show their poster under reduced motion). Your hero moment may play **once**, never retype in a loop, and must show its finished state under `prefers-reduced-motion`.
- WCAG AA on rendered pixels including text over photos, 44px targets, visible 2px `#B69CFF` focus ring, keyboard-operable.
- Mobile first screen at 390×844: headline, primary action and the service-area line visible; no dead band over 64px.
- The same job runs through the page: the flat-pack bookshelf (composer example → request card → quote → proof photo).
- Pre-filled requests: service tiles and chips link to `/get-help?service=<slug>`; the composer submits to `/get-help` (Martin hasn't decided carry-over; just link it).

## How to work
1. Sketch the page's rhythm first (in your work folder): section order, beats, what each section's first glance shows at 390 and 1440. Then build.
2. Build, screenshot (Python Playwright with `/usr/bin/google-chrome`; serve the vault with `python3 -m http.server` from `/home/claude/vault-new` so relative paths resolve), **look at your screenshots**, and iterate at least three times. Compare each section side by side with its references in `05-References/landing/`; fix anything that looks cheaper, busier or more templated.
3. Run the scanner: `node /home/claude/scan/avoid-ai-design/scripts/detect.mjs <file>` (read its usage first); fix every finding or justify it.
4. Measure contrast on rendered pixels, check targets and keyboard order, and test reduced motion.
5. Self-score with the Quality Scorecard (all 11 checks, per section, phone and desktop) and write the logo swap test paragraph. Be strict; an independent reviewer will re-score.

## Report (your final message), concise
- The defining moment in two sentences, and how the page carries the bolt structure and dusk-to-night arc.
- Scorecard table (per check, lowest section named), the logo swap paragraph, scanner result, contrast minimum.
- NEW COPY (any string not in the copy deck).
- What you'd change with another round; anything you were unsure about.
