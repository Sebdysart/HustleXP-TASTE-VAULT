# Round F system: the round E system, with the critique fixes and the founder's decisions

Direction (unchanged since round D): dark page, violet from the crystal logo, the live AI intake demo in the hero, product UI over people photos. Round F keeps E's tokens and fixes what both critiques found in code. Source: `/home/claude/north-star/work-full-f/` (`src.html`, `style.css`, `demo.js`, `build.py`, `grade_f.py`).

## Surfaces, violet, ink (unchanged from E)
`--canvas #07060B` page · `--inset #0D0B14` recessed screens, the How it works fields · `--card #15121B` in-flow cards, the trust frame, the footer frame · `--raised #1E1A28` every product surface and proof chip · `--line .08` · `--line-strong .14`.
`--violet #7B1AFB` the two violet fields, the primary button, customer bubbles, done lifecycle segments · `--lit #B69CFF` focus, current step, chosen, checks, monograms · `--lit-tint .14`.
Ink: `#F5F4F2` / `#D1CCD5` / `#B5AFBD` / `#8F899A` (large only).

## Type
- **Display (new, founder's request): Bricolage Grotesque 800**, SIL OFL 1.1, local file `fonts/bricolage-grotesque-opsz.woff2` (77 KB, licence beside it). Used only for the H1, the section heads and the wordmark. Alternatives in `type-options.webp` (Archivo condensed, Unbounded).
- **Everything else: Manrope** (500 / 600).
- Seven sizes: 88 / 48 / 32 / 20 / 16 / 14 / 12 at 1440; 52 / 32 / 28 / 18 / 16 / 14 / 12 at 390. The H1 is back on its 88 token.
- **One section-head grammar:** a short sentence that ends with a period. "Checked before it reaches you." · "Pick a job, or describe your own." · "Here’s how it works." · "Real jobs, done by local businesses." · "For service businesses on the Eastside." · "Good to know." · "Tell us what’s on your list."

## Shape and depth
Four radii (10 / 20 / 28 / pill). Border 1 px. One elevation. **One overlap: 24 px (`--hang`)**: the chat crosses the field's left edge by 24, the quote overlaps the photo by 24 and hangs 24 past the field's right and bottom edges, the business request card overlaps the photo by 24, the mobile chat and mobile request card overlap their photos by 24. One photo inset in a violet field: 24 on every side.

## Components (one of each)
- **Primary button** violet pill 48. One working violet button per screen. The nav button is an outline while the hero's own button is on screen and turns violet once it scrolls away. On the violet business field the primary is white.
- **Secondary button** outline pill 44, 14/600.
- **In-illustration control** (new rule): actions inside product pictures ("Choose this quote", "Send a quote", "Confirm complete") are outline pills, never violet primaries. Chosen = lit border + lit tint + a solid lit check + "Quote chosen · Payment comes next".
- **Business identity**: a 36 px monogram tile (lit on lit-tint, radius 10), a role name (14/600) and a meta line of true facts only (12/500: "Insured", "Quote reviewed by HustleXP"). No ratings, counts or invented numbers.
- **Quote** (one schema everywhere): identity · one-line scope · "Quote before tax" · total 32 · Service price, HustleXP platform fee, Timing · the outline control.
- **Lifecycle** (the page's one progress model): four labelled segments, Describe · Quote · Approve · Done. Hero chat (desktop and phone) and the proof card.
- **Proof chip** (new): a raised pill over a photo, 36 px lit icon disc, 14/600 title, 12/500 line. Trust photo (3), painter photo (1), the quote tile (1).
- **Chip** 24 pill: "Example" (neutral), "New request" (lit).
- **Check** 20 px; pending = ring + pulsing dot.

## Layout notes
- **Hero 1440:** copy column + a 760 px stage, 744 px tall (≤780), so the trust frame starts at y 880. Measured: chat top 160 = H1 top 160; chat bottom 691 = last copy line 691; field 944–1368; photo 968–1344 × 120–540; sheet 992–1392 × 516–840. JS (`align()`) keeps the chat on the copy's top and bottom lines at every width ≥1200.
- **Hero sheet:** fixed 324 px from the first frame; layers crossfade inside it (request filling → behind the scenes → quote → chosen). Its box never moves (sampled every 25 ms through a full run: no change).
- **How it works:** a 7/5/12 bento. UI rendered at 0.85 (`zoom`) on an inset field, with a 48 px fade at the bottom instead of a hard crop. The proof card ends on "Confirm complete".
- **Trust:** a card-ladder frame (card → photo → raised chips), photo 7/12, copy 5/12, three promises. A hidden, empty slot for 1–3 neighbour recommendations (`[data-voices]`, comment in the HTML says how to fill it; never invent a quote).

## Imagery
Seven files (six photos + the footer scene), one grade (`grade_f.py`): one warm balance, shadows to the canvas hue, then mean luminance 102, luminance SD 55, mean HSV saturation 36 for every photo (measured on output; E ranged SD 40–77 and saturation 24–40). The two 1280 px video stills are upscaled to 1760 with Lanczos and a mild unsharp mask. Crops are CSS (`object-position`) per breakpoint: 390 hero 30% 66% (face + phone), 390 business 62% 62% (hands + phone). The 3D characters are unchanged (founder): only size and position changed, evened out by alpha area (`--s` 0.71–1.0).

## New strings (round F; not yet in the copy deck)
- Offer (founder): "No HustleXP platform fee on your first job." (under the hero examples) and, in the cost answer, "Your first job has no HustleXP platform fee."
- Fee (founder): cost answer now "The business sets its price. HustleXP adds a 7.5% platform fee, shown on the quote before you pay. Your first job has no HustleXP platform fee." (The demo numbers already work out to 7.5%.)
- Characters (founder): kept as they are, purple uniforms included.
- Section heads (grammar): "Checked before it reaches you." · "Pick a job, or describe your own." · "Here’s how it works." · "For service businesses on the Eastside." · "Good to know." · "Tell us what’s on your list."
- Identities: "Redmond plumbing business" (RP), "Bellevue assembly business" (BA), "Kirkland cleaning business" (KC); meta "Insured · Quote reviewed by HustleXP".
- Scopes: "Replace the faucet cartridge and test for leaks" · "Assemble and anchor with the included wall strap" · "Full clean, extra time on the kitchen and bathroom". Timing: "Fri, Dec 4, afternoon" (faucet), "Fri, Dec 4, morning" (cleaning).
- Chat: "Got it. Here’s your request." (replaces "…or continue to the details"); "Show N earlier messages".
- Hero sheet: "Your request", "Filling in the details", "Ready for quotes", rows Job / Fixture / Issue / Shut-off (and per job), "Asking", "Local businesses quote once the request is complete.", "Behind the scenes", "Opened your request", "Sent a quote", "HustleXP reviewed the quote", "This example is sped up.", "Quote chosen", "Payment comes next".
- Stage note: "Example: businesses and prices are illustrative."
- Proof chips: "Quote reviewed / By HustleXP, before you see it" · "Insured business / Proof of insurance shown" · "Pay after you approve / At checkout, once you choose" · "Proof photos sent / Ready for you to confirm".
- Promise line shortened: "Each quote shows the scope, the time and the price, platform fee included."
- Business card: "Scoped by HustleXP" + Item / Room / Materials / Timing; "Send a quote" (outline).
- Proof card: "Sent proof photos · Sat, Dec 5", "Confirm complete", "Ask a question".
- Captions: "Pressure washing · Kirkland", "Interior painting · Redmond".
- FAQ: new question "What does “Quote reviewed” mean?" / "A person on HustleXP’s team approves every quote before it reaches you. The label on a quote means that check is done." Support card: "Still have a question?" / "Our support team can help before you start, or any time from your task." / "Contact support".
- Nav: "Services" link added.

## Measured (round E vs round F, `work-full-f/measure_e.py`, `?poster`, computed styles of visible elements)
| | E 1440 | F 1440 | E 390 | F 390 |
|---|---|---|---|---|
| Page height | 5,830 | 6,345 | 6,743 | 8,059 |
| Radii | 4 | 4 | 4 | 4 |
| Font sizes | 7 (H1 84) | 7 (H1 88) | 7 | 7 |
| 800 weight | 9 | 10 (H1, 7 heads, 2 wordmarks) | 9 | 10 |
| Button signatures | 7 | 7 | 7 | 7 |
| Real chips | 2 | 2 | 2 | 2 |
| Check component | 1 | 1 (two states; 17/27 px readings are the same check at 0.85 zoom) | 1 | 1 |
| Progress models | 1 (7-step hero, 4-step elsewhere) | 1 (4 named steps everywhere) | 1 | 1 |
| Floating-card paddings | 3 | 4 (+ the new proof chip) | 2 | 4 |
| Quote schemas | 2 | 1 | 2 | 1 |
| Violet primaries per screen | up to 3 (2 inert) | 1 | | |
