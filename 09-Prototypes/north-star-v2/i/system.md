# Round I system: round H polished against the reference board (critic's gaps.md)

Source: `/home/claude/north-star/work-full-i/` (`src.html`, `style.css`, `demo.js`, `build.py`, `encode.py`; checks `cap.py`, `capm.py`, `side.py`, `collide.py`, `contrast.py`, `a11y.py`, `vcheck.py`, `tgt.py`, `weight.py`). Side-by-sides: `work-full-i/side/side-*.webp`. Everything not listed is round H's.

## Tokens
- Surfaces lifted: `--card` #1C1824 (was #15121B), `--raised` #26212F (was #1E1A28), new `--tile` #221D2B for service cards. Canvas and inset unchanged.
- Section heads 64 (40 under 960, 56 at 960-1199). Quote totals: Archivo 800 display numerals, 48 in the hero, 44 in How it works.
- Product UI: chat 16/1.5, meta 13 (`--fs-chat`, `--fs-meta`), rows 15. Marketing body 18 (`--fs-body-l`) in trust and sub-lines.
- Rhythm: `--sec` 120, `--sec-l` 160 above the people band, the business field and the FAQ, `--sec-s` 96 from trust to Nextdoor.

## Sections
- **Nav:** Services opens a raised panel 8 under the bar (6 services with a 48 character thumb, title 15/600, line 13; then the 6 more services as rows). Hover (mouse), click, Enter, Space or ArrowDown opens; Escape closes and returns focus; focus-out or an outside click closes; opacity + 4 px rise, 200 ms. Under 960: a 44 menu button with a sheet of the three section links at 24.
- **Hero:** copy column = H1, lead, input, chips + "Try the demo" (a button: starts the demo, never navigates), one fine-print block (offer + area). Julie's quote and "Or try an example" left (the group keeps its sr-only name). Input focus drops the deck's 3 example requests under the pill (combobox list, 48 rows, absolute, 200 ms; arrows, Enter, Escape). Stage: chat 360, quote 440 with $193.50 at 48, the 4:5 gutter clip in the field above the quote. The chat rests on a message boundary (never a sliced bubble).
- **Default job: gutters.** Chip "Clean my gutters" first. Script: "I need the gutters on my house cleaned out. They’re full of leaves." / "How many stories is the house, and about how long are the gutters?" / "Two stories, about 140 feet of gutter around the house." / request "Clean the gutters on a 2-story home" (About 140 ft of gutter, full of leaves.). Quote: Redmond gutter business, Insured · Quote reviewed by HustleXP, "Clear all 140 ft of gutter and haul the leaves away", $180.00 + $13.50 fee (7.5%) = $193.50, Sat, Dec 5, morning.
- **Clip:** `video/hero-gutters.{mp4,webm,webp}` from the founder's v1.mp4: warm grade (warm.cube), 720x900, audio stripped, plays once and holds on its last frame (no clean ping-pong without leaves reversing: the only leaf-free stretches are under 0.5 s). Poster = its first frame, so load has no jump. MP4 781 KB, WebM 703 KB, poster 72 KB.
- **Trust:** two chips (Quote reviewed, Insured business), titles 22, body 18, deck's promise 1 string.
- **Nextdoor (own section):** head + sub-line + "Recommended on Nextdoor" (plain text; `NEXTDOOR_URL` in demo.js turns it into a link) on the left, sticky; three feed posts on the right (Julie 19 Jun, Dennis 19 Jun, Dennis 2 Jul): initial avatar, name, neighborhood · date, verbatim body (round H cuts), Nextdoor's tags in its order, embedded HustleXP · Redmond, WA row. Under 600 Julie is sentences 1 and 5 with "…".
- **Services:** "What can we help you with?"; 184 cards on `--tile`, character ~140 tall cropped by the bottom edge with a 0.75 px light rim (edge, not glow), white "Get a quote" pill. Under 600: 3 x 2 tiles of 116 (64 character, 14 label).
- **How it works:** "How it works" (deck); numerals 15 + titles 28; chat 520 at 16, quote 420 with 44 total, "Choose this quote" lit on arrival and "Quote reviewed" landing on the quote's foot at 280 ms; proof photo 560 x 380; "Try the demo" after the tiles. Under 960 tile 1 shows the last two messages and the request.
- **People band:** one 640-tall wash frame, the paint clip as a 380 x 480 inset over its right edge and foot by 48, lifted, with the proof chip; no captions.
- **Business:** "Run a service business on the Eastside?" on two lines; request card overlaps the photo by 120.
- **FAQ:** the deck's five; "Quote reviewed" folded into the cost answer; chevron in a 32 bordered square; answers 60ch, open in place (grid rows + opacity, 240 ms).
- **Footer:** one framed card (1344, radius 28, 1 px line-strong, 48 from the edges); the scene ends 40 above the links on solid ground; full area line; "Describe your task" added to Product.

## New strings (not yet in the deck)
The gutter script and quote above; "Clean my gutters"; "Example requests" (sr-only list name); "Menu" (button label); "Redmond, WA"; "Julie F.", "Dennis W.". The cost answer's added sentence: "A person on HustleXP’s team reviews every quote before it reaches you; that’s what “Quote reviewed” on a quote means." Note: gutter cleaning is not in the deck's services list.
