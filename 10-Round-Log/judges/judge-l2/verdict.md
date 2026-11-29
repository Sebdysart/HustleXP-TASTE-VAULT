# Judge L2: north-star-v2/l verdict

I scored 108 images: 18 from HX (1440 and 390) and 90 references. Reasons are in `scores.tsv`; the unblinded data is in `joined.json`. Geist and Manrope loaded, no images broke, and the videos were frozen on their posters.

**Limits.** The test is not fully blind: the HustleXP name shows in every HX capture, and I took those captures myself. The references are lower-resolution crops. Two are fragments (Angi's icon row, Bark's logo strip), which pull the reference average down by 0.13.

## Scores (desktop/phone; crops from one site separated by commas)

| section | site: score |
|---|---|
| hero | **HX 7.5/7.5**; uber 8/7, ext 8; thumbtack 8/7; airtasker 8/7; doordash 7/6, ext 7; moov ext 7 |
| services | **HX 7/7**; thumbtack 8/7; flowform ext 8; uber 7/7, ext 7; taskrabbit 7/6; pin7 ext 7; angi 5/5 |
| how it works | **HX 7.5/7**; stripe 9,9,9/8; ramp 8,8/7; mercury 8,8/6; linear 8,7/7; airtasker 6,6,6.5/7,6,6 |
| trust | **HX 7/7**; mercury 9/8; wise 8,8/8; doordash ext 8; airtasker ext 8; thumbtack 6/5; bark 4/3 |
| Nextdoor/reviews | **HX 6.5/6**; wise 7/7; opendoor 7/6; chime 6/5 |
| media band | **HX 6/6**; apple 9/8; square 8/8; figma 8/6 |
| businesses | **HX 7.5/7**; airtasker ext 8; square 7/8; uber 7/7; doordash 7/6; thumbtack 6/6 |
| FAQ | **HX 7.5/7**; wise 7,6/7; stripe 7/6; ramp 6/6 |
| footer | **HX 8/7**; pinverst ext 7.5; moov 7/7; linear 7/6.5; stripe 7,7/6; mercury 6/6 |

## HX against the references

| section | HX | ref avg | ref best | gap | judge L's HX |
|---|---|---|---|---|---|
| hero | 7.50 | 7.27 | 8 | +0.23 | 6.75 |
| services | 7.00 | 6.73 | 8 | +0.27 | 6.50 |
| how it works | 7.25 | 7.34 | 9 | -0.09 | 7.00 |
| trust | 7.00 | 6.82 | 9 | +0.18 | 7.25 |
| reviews | 6.25 | 6.33 | 7 | -0.08 | 6.50 |
| media | **6.00** | 7.83 | 9 | **-1.83** | 6.25 |
| businesses | 7.25 | 6.89 | 8 | +0.36 | 6.75 |
| FAQ | 7.25 | 6.43 | 7 | +0.82 | 7.50 |
| footer | 7.50 | 6.70 | 7.5 | +0.80 | 7.25 |
| **page** | **7.00** | **6.97** | | **+0.03** | 6.86 (gap -0.37) |

My reference average runs 0.26 below judge L's, so compare gaps: -0.37 became +0.03. Hero, services and businesses rose about half a point each; the corner wedges and floating underlines judge L flagged are gone. Trust, reviews, media and FAQ moved within judge noise (a quarter point or less).

**Can you tell it is the weaker page on craft alone?** Against the whole pool, no. It ranks 13th of 22 sites, level with Ramp, Moov and Figma, above Airtasker, DoorDash, Thumbtack, TaskRabbit, Opendoor, Chime, Angi and Bark, and top in FAQ and footer.

Against the leaders, yes. Apple, Square, Stripe, Mercury and Wise beat it by 1.5 to 3 points in media, how it works and trust. Three things give it away:

- The media band: one soft still, with no caption, control or second beat.
- Generated-looking imagery: the gutter, driveway, workshop and montage photos, and the 3D mascots.
- Sameness: every section is a near-black, violet-tinted card with a 16px radius.

## 10 changes, ranked by lift on the weakest scores

1. **Media band (6.0).** The frame is a bare 1344×756 still.
   - Keep the 44px pause control always visible; it now shows only on keyboard focus.
   - Add a 13px job-and-town caption chip at bottom left.
   - Float one product chip ("Proof photo sent") over the film.
   - Add a row of three 16:9 stills, about 430px wide, below.
   - Lay a 4% SVG grain over it.
   - Lift: +1 to +1.5.
2. **Reviews (6.25).** `#nd-h` sits in a 320×483 column that is mostly empty.
   - Fill it with a Nextdoor mark and a 96px "29".
   - Add 40px initial avatars to the bylines.
   - Both small quotes are Dennis W.'s; use a second reviewer.
   - On phone, keep the hanging quote mark at least 16px from the screen edge.
3. **One photo grade.**
   - Give the hero, trust, business and room photos the same `saturate(.9) contrast(1.05)` plus the grain.
   - Crop toward hands and tools, away from smooth faces.
4. **Trust.** Replace the three-line list with a drawn insurance-proof card (business, insurer, coverage, verified date) in the quote-card style. Product UI is this page's strongest material.
5. **Services type scale.**
   - Titles run 28/22px on desktop and 22/18/15px on phone. Set 24px and 18px, keeping the feature tile larger.
   - The "More services" tile is half empty. Put its chips in an equal 4-column grid at the top.
6. **How it works.**
   - Drop the step tiles' fill and border so the UI cards are the only surfaces.
   - Move the orphaned "Try the demo" link into the header row as a button.
   - On phone, cut the chat to three bubbles; the section is 1,985px tall.
7. **Hero.**
   - The left column stacks seven items. Keep headline, subhead, input and chips; make the fee line a 13px helper; drop the area line.
   - On phone, hide the price-breakdown rows to cut about 150px of the 1,194px hero.
8. **Rhythm.** Give reviews or FAQ a lighter full-bleed tone (#121017) so the page has a tonal break.
9. **Phone footer.** Company sits alone under a 2-column grid. Use 3 columns, and reduce link spacing from 44px to 36px.
10. **Businesses.** Let the request card overlap the photo's bottom edge by 48px. On phone, cap the photo at 180px.

Changes 1 to 5 should reach about 7.3 to 7.4. Changes 6 to 10 add about 0.1.

## What code cannot fix

- **Photography and footage.** The montage, gutter, driveway and workshop images are smooth and staged; the grade hides only part of it. Cost: about -1.0 on media, -0.3 to -0.5 each on hero, trust and businesses.
- **Characters.** Generic 3D mascots, against Airtasker's custom drawing. Cost: about -0.5 on services.
- **Proof volume.** 29 Nextdoor recommendations, against millions of reviews. Cost: about -0.5 on reviews.
- **Product depth.** A chat, a quote and a tracker, against Stripe's and Ramp's dashboards. Cost: about -0.5 on how it works.
- **Brand.** Violet, Geist and near-black are competent but not ownable. Cost: about -0.25 page-wide.

Code tops out near 7.4. Real footage and photos, commissioned illustration and more reviews would add about 0.5.
