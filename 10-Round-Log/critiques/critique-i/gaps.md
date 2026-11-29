# Round I gaps (critic, round H measured at 1440 and 390)

Side-by-sides: `side-<section>.webp`. Numbers come from `shots/probe.json`.

**What holds the page at 7:** every section head is 48px (`--fs-head`). Every surface is `#15121B` on `#07060B` (about 4 L\* apart; Uber's card on black is about 16). Every section has the same 120px padding. Product UI is drawn at 12–14px. The result is one flat layer repeated nine times, and the references have scale contrast and lifted surfaces.

## Nav + menu: 5/10 (Moov mega menu, Linear clip)
1. There are no menus. Give "Services" a Moov-style panel: 3×4 rows, each a 40px character thumb, a 15px/600 title and a 13px muted line. `--raised`, 20px radius, `--lift`, 8px under the bar. Opacity plus 4px rise at 200ms; the page behind doesn't move.
2. At 390 there is no menu button, so the section links can't be reached. Add a 44px button that opens a sheet with the 3 links at 24px.

## Hero: 6.5/10 (Uber, Thumbtack, DoorDash, Airtasker become-a-tasker)
1. The left column has 12 elements; Uber has 5 and DoorDash 4. Cut it to 7: H1, lead, input, chips, and one 14px fine-print block (offer + area). Drop "Or try an example". Move Julie's quote out, because the same sentence repeats in Trust.
2. The quote card isn't the largest product surface (rule 5): chat is 336×533, quote 400×324. Make the quote 440 wide with "$118.25" at 48px Archivo 800 (Airtasker's "$179" is display numerals; ours is 32px Manrope). Make the chat 360 wide, ending above the quote.
3. Chat text is 14px and meta 12px; rule 5 says 15–16. Use 16/1.5 and 13.
4. There is no text link beside the action (Uber pairs one). Add "Try the demo" (deck), 16px underlined, at the right end of the chip row.
5. Focusing the composer does nothing. The DoorDash and Uber clips drop a list in place. On focus, show the deck's 3 example requests under `.ask-pill`, absolutely positioned, 48px rows, `--raised`, 200ms, no layout shift.
6. Phone (1,556px tall): the chat opens on a sliced bubble, so start it at a message boundary. "Clean before guests" is cut at the edge, so wrap the chips.

## Trust: 6/10 (Airtasker trust-and-safety, Thumbtack, Mercury)
1. The head is 48px set 355px wide; Airtasker's is about 64px condensed. Use 64.
2. Promise titles are 20px and body 16px; rule 4 says the body is 18. Use 22/18 with 28px gaps.
3. The chip "Pay after you approve" uses a title the deck retired on 11-24. Keep two chips, as Airtasker does: Quote reviewed and Insured business.
4. Phone: the section is 1,804px tall, which is longer than Mercury's, flagged "too long." The Nextdoor fix below takes it under 1,000.

## Nextdoor proof: 4/10
The Thumbtack and Bark shots contain no review cards (Bark's is a press row), so model it on the source posts in `work-full-h/nextdoor/`. Today it's pull quotes in letter layout, with the author last, quote marks, a 24px head, and Dennis's tags missing (his screenshots show four on each post). Rebuild:
- **Own section after Trust.** Left 4/12: "29 recommendations on Nextdoor" at 64px Archivo, the sub-line at 18px, and a "Recommended on Nextdoor" link (16px/600, underlined) to the business page. Right 8/12: the feed, max 720, posts 16px apart. At 390, one column.
- **Post card:** `--raised`, 1px `--line-strong`, 16px radius, 24px padding.
  - Header: a 40px initial avatar on `--lit-tint` (Dennis's real avatar is an initial), the name at 16px/600 ("Julie F."), and meta at 14px dim: "Union Hill · 19 Jun".
  - Body at 17px/1.6, no quote marks, verbatim with the existing "…" cuts.
  - Text-only tag pills (32px, 13px/600) in Nextdoor's order. Julie: Great Service, Would Experience Again, Great Value, Top Quality. Dennis 19 Jun: Great Service, Would Experience Again, Top Quality, Great Value. Dennis 2 Jul: Top Quality, Great Service, Great Value, Would Experience Again.
  - An embedded business row like Nextdoor's: 64px, `--inset`, our mark at 32px, "HustleXP" 15px/600, "Redmond, WA" 13px.
  - No street address, stars, reaction counts, Nextdoor glyphs or green.
- **Three posts in date order:** Julie 19 Jun, Dennis 19 Jun, Dennis 2 Jul. The same neighbour twice shows repeat use without a claim.
- **Phone:** excerpt Julie to sentences 1 and 5 with "…".

## Services: 5/10 (Uber explore cards, Thumbtack)
1. Cards are 437×124 with a character about 60×90, dark purple on `#15121B`, so it vanishes. Uber's cards are 425×183 with a lit object about 120px wide. Make cards 184px on `#221D2B` with the character 140px tall, bottom-right, cropped by the card edge.
2. The only action is a 12px arrow glyph. Add a "Get a quote" pill (deck): 36px, white, 14px/600, bottom-left, as Uber's "Details".
3. Phone: 6 rows take 778px. Use Uber's 3×2 grid of 110px tiles (64px character, 14px label), about 380px.
4. The head isn't the deck's "What can we help you with?". Revert it or get it listed.

## How it works: 6/10 (Mercury, Airtasker, Ramp)
1. UI is shrunk: chat 14px, meta 12px, total 32px, shots 391/340px inside 777/551 tiles, so about half of each tile is empty. Use `.chat-shot` 520 wide at 16px, `.quote-shot` 420 with a 44px total, and a proof photo of 560×380 (was 266×199).
2. Step titles are 20px; Airtasker's are about 40. Use 28px/600 with a 15px muted numeral above.
3. "Try the demo" (deck) is missing. Put one text link after the tiles (Mercury's "Launch demo").
4. Step 2 echoes the hero's quote card. Show its arrival state, with "Choose this quote" lit and "Quote reviewed" landing at 280ms, against the hero's "Quote chosen".
5. Phone: tile 1 crops before "Got it. Here's your request." Show the last 2 messages and the request row.

## People band: 5.5/10 (Square, Apple; Flowform, pin7)
1. It's a 2-up gallery with captions under it; Square puts one frame and nothing else. Make it one 1344×640 frame (wash), with the paint clip as a 380×480 inset overlapping the right edge by 48px with `--lift`, and the proof chip on the inset.
2. The 14px grey captions under the frames: make them 13px pills on the frame (Thumbtack's "Kitchen remodel"), or drop them.
3. Use 160px of padding above and below so the band reads as the pause (Apple).

## For businesses: 7/10 (Uber, Square, Thumbtack)
1. The head wraps to 3 lines in a 427px box. Use max-width 640 at 64px for 2 lines.
2. The request card overlaps the photo by only 24px. Use 120px, as Airtasker's card sits about a third over its photo.
3. The head isn't the deck's "Run a service business on the Eastside?". Revert it or get it listed.

## FAQ: 7.5/10 (Ramp, Stripe)
1. There are 6 questions; the deck says 5 (Ramp has 4, Stripe 5). Fold "Quote reviewed" into the cost answer, or get it listed.
2. Put the chevron in a 32px bordered square with an 8px radius (Ramp).
3. Answers are 681px wide; cap them at 60ch. Open in place with height and opacity at 240ms (Stripe clip).

## Footer: 7/10 (Pinverst, Linear)
1. Pinverst is a framed card; ours is full-bleed. Use a 1344 frame with a 28px radius, 1px `--line-strong` border and 48px margin.
2. The lake reflection runs behind the links (y 520–600). End the scene 40px above them on solid canvas.
3. Use the full area line (deck), not "Serving the Eastside.", and add "Describe your task" to Product.

## The 15 fixes that move the score most
1. Nextdoor rebuilt as feed posts in its own section.
2. Hero quote card becomes the largest surface (440 wide, 48px total); chat 360 wide at 16px.
3. Section heads from 48 to 64px (from 32 to 40 at 390) everywhere.
4. Surface lift: `--card` #15121B→#1C1824, `--raised` #1E1A28→#26212F; re-check AA.
5. Hero left column from 12 elements to 7; Julie's quote leaves the hero.
6. How it works UI at real size (16px chat, 44px total, bigger shots and photo).
7. Services: 184px cards, 140px characters, "Get a quote" pill.
8. People band: one framed clip with an overlapping inset clip.
9. Services mega menu, plus a phone menu button.
10. Composer focus list.
11. Phone pass: services grid, Nextdoor excerpt, HIW tile 1 shows the request, chat starts at a message boundary.
12. 18px marketing body in trust and sub-lines.
13. Business card overlaps the photo by 120px; head on 2 lines.
14. Framed footer, with the scene ending above the links.
15. Vary rhythm: 160px around the people band and business field, 96px between Trust and Nextdoor.

## Gaps that need assets we don't have (not counted above)
- The URL of the Nextdoor business page. Until we have it, "Recommended on Nextdoor" stays plain text, never a dead link.
- Brightly lit renders of the 3D characters. The dark uniforms lose against dark cards; the CSS lift helps but doesn't fix it.
- The board's Redmond-street footer scene, which needs new generation (on hold).
- A single 15s film for a Square-style one-frame band (fix 8 works with the two existing clips).

The reference clips were recorded frame by frame, so the ms values come from rule 3.
