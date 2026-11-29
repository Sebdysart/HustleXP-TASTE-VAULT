# Blind judge, north-star-v2/l: verdict

108 images scored blind (18 HX at 1440/390, 90 references); reasons in `scores.tsv`.

## Scores (desktop / phone; crops from the same site separated by commas)

| section | scores by site |
|---|---|
| hero | **HX 7/6.5**; thumbtack 8/7.5; uber 8/7; airtasker 8/7; doordash 7/5; ext uber 7.5, doordash 7, moov 7 |
| services | **HX 6.5/6.5**; thumbtack 7.5/7; uber 7/6.5; taskrabbit 7/6; angi 5/5; ext uber 7, flowform 8, pin7 8 |
| how it works | **HX 7/7**; stripe 9,9,9/8.5; ramp 9,8.5/8.5; mercury 8.5,8.5/7; linear 8.5,7/8; airtasker 7,7,7/7,7,7 |
| trust | **HX 7.5/7**; wise 8.5,8.5/8.5; mercury 8.5/8; thumbtack 7/6; bark 5/4; ext airtasker 8, doordash 7.5 |
| reviews | **HX 6.5/6.5**; wise 7.5/7; opendoor 7/6.5; chime 6.5/6 |
| media | **HX 6.5/6**; apple 9/8.5; square 8/8; figma 8/6 |
| business | **HX 7/6.5**; square 7/7.5; uber 7/6.5; thumbtack 6.5/6.5; doordash 6.5/6; ext airtasker 7.5 |
| FAQ | **HX 7.5/7.5**; wise 7.5,7/7.5; ramp 7/7; stripe 6.5/6.5 |
| footer | **HX 7.5/7**; ext pinverst 7.5; linear 7/7; mercury 7/7; moov 7/7; stripe 7,7/6 |

## HustleXP against the references

| section | HX | refs | gap | judge J, page j |
|---|---|---|---|---|
| hero | 6.75 | 7.18 | -0.43 | 6.5 |
| services | 6.50 | 6.73 | -0.23 | 7.0 |
| how it works | 7.00 | 7.95 | **-0.95** | 7.0 |
| trust | 7.25 | 7.23 | +0.02 | 7.0 |
| reviews | 6.50 | 6.75 | -0.25 | 7.0 |
| media | 6.25 | 7.92 | **-1.67** | 6.5 |
| business | 6.75 | 6.78 | -0.03 | 7.5 |
| FAQ | 7.50 | 7.00 | +0.50 | 8.0 |
| footer | 7.25 | 6.95 | +0.30 | 7.5 |
| **page** | **6.86** | **7.23** | **-0.37** | 7.11 (gap -0.25) |

My reference average runs 0.13 below judge J's, so compare the gaps. Page l's gap (-0.37) is level with page j's (-0.25) within judge noise, so this is no gain. The hero and trust rose; services, reviews, business and FAQ fell. The flaw I marked most often is new this round: the corner wedges, a floating violet underline in card headers, and one 155° gradient on every card. They read as artifacts.

**Is it distinguishable as weaker?** Against the craft leaders, yes. It ranks 16th of 22 sites at 6.86. That is below Uber, Thumbtack and Airtasker (7.0–7.25), and well below Ramp, Mercury, Wise, Stripe, Linear and Apple (7.5–8.75). It is above DoorDash, TaskRabbit, Opendoor, Chime, Angi and Bark. Two sections give it away:

- **Media:** one soft still in a double bezel, with no caption and no second beat.
- **How it works:** monotone cards inside cards, with empty voids.

FAQ, footer, trust and business match the references or beat them.

## 10 changes, ranked

1. **Media.**
   - Set `.ppl-frame` padding to 0, keeping the 1px hairline.
   - Add a 13px job-and-town caption chip and a 40px pause control.
   - Add a row of three 240px job stills below.
   - On phone, use `object-position` to centre the subject.
2. **Ornaments.** Delete the `.facet::after`, `.svc::before` and `.tile::after` wedges, and the `.panel-head`/`.nd-cap` `::after` underlines. They appear in six sections.
3. **How it works.**
   - Make step tiles flat #0c0b10 and UI cards #2a2433 with a 24px shadow.
   - Desaturate the user chat bubbles.
   - Top-align step 2's quote card, which has about 70px empty above it.
   - Move step 3's checklist into its empty left column (about 300px).
4. **Services.**
   - Raise `--fig` from 270px to about 340px, or cut `--row` from 248px to 200px, so the figures fill the tiles.
   - Replace the six "Get a quote" pills with a whole-tile link and a 20px arrow.
   - Drop the `.svc-foot` hairline.
   - Give the "More services" chips equal widths.
5. **Reviews.**
   - Add a Nextdoor source mark in the cap.
   - Add 40px initial avatars on the bylines.
   - Fill the empty right third with "29" as a 96px numeral.
6. **Business.**
   - Make `.biz .btn-primary` a white pill with violet text. It now inherits the dark secondary style and looks muddy.
   - Replace the flat diagonal with a soft radial highlight.
   - On phone, cap the photo at 200px (the panel is 1,338px tall).
7. **Desktop hero.**
   - Cut the left column to headline, subhead, input and chips.
   - Make the fee line a 13px helper and move the area line to the footer.
   - Keep one "Example" label, not three.
8. **Phone hero.**
   - Give the photo and the card the same 16px gutters.
   - Let the card overlap only the photo's bottom 96px, and cap the photo at 240px.
   - Drop the caveat line; the first screen is 1,266px tall.
9. **Footer.**
   - Soften the hard violet band in the sky.
   - On phone, set Company in two columns.
10. **System.** Keep the gradient on the hero quote card only. Use flat fills with a 1px top highlight elsewhere, so depth comes from contrast.

Changes 1–6 should reach about 7.2–7.3, level with the references.

## What code cannot fix

- **Footage and photos.** The media still and the hero's gutter photo look soft and generated. The trust and workshop photos are better but posed. Cost: **about -1.0** on media and **-0.3 to -0.5** on hero, trust and business.
- **Characters.** Generic 3D mascots, against Airtasker's custom drawing and Thumbtack's photography. Cost: **about -0.5** on services.
- **Product depth.** A chat, a quote and a tracker, against full dashboards. Cost: **about -0.5 to -0.8** on how it works.
- **Proof and brand.** 29 Nextdoor recommendations against millions of reviews. Violet plus Geist is competent but not ownable. Cost: **about -0.5** on reviews and trust, and **about -0.3** page-wide.

Code alone tops out around 7.3. Real photography, commissioned illustration and more product surface add another 0.4–0.6.
