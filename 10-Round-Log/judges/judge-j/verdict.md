# Blind judge, north-star-v2/j: verdict

108 images, scored blind: 18 HX captures (1440/390, from the vault root, assets loaded) and 90 references. Reasons for each image are in `scores.tsv`.

## Scores (desktop / phone; crops of one site separated by commas)

| section | site | score |
|---|---|---|
| hero | **HX** | **7 / 6** |
| hero | airtasker; thumbtack; uber; doordash; uber, doordash, moov ext | 8/8; 8/7; 8/7; 7/6; 7, 7, 7 |
| services | **HX** | **7 / 7** |
| services | thumbtack; uber; taskrabbit; angi; uber, flowform, pin7 ext | 8/6; 7/7; 7/6; 6/5; 7, 8, 8 |
| how it works | **HX** | **7 / 7** |
| how it works | stripe; ramp; mercury; linear; airtasker | 9,9,9/8; 9,9/8; 9,9/7; 9,8/8; 7,7,7/7,7,7 |
| media | **HX** | **7 / 6** |
| media | apple; square; figma | 9/8; 8/8; 8/6 |
| trust | **HX** | **7 / 7** |
| trust | wise; mercury; thumbtack; bark; airtasker, doordash ext | 9,9/9; 9/8; 8/6; 6/5; 8, 8 |
| reviews | **HX** | **7 / 7** |
| reviews | wise; opendoor; chime | 7/7; 7/6; 6/6 |
| business | **HX** | **8 / 7** |
| business | uber; thumbtack; square; doordash; airtasker ext | 7/7; 7/7; 7/7; 7/6; 8 |
| FAQ | **HX** | **8 / 8** |
| FAQ | wise; stripe; ramp | 7,7/7; 7/7; 7/7 |
| footer | **HX** | **8 / 7** |
| footer | linear; stripe; mercury; moov; pinverst ext | 8/8; 7,7/6; 7/7; 7/7; 7 |

## HustleXP against the references

| section | HX | refs | gap | judge i (page i) |
|---|---|---|---|---|
| hero | 6.5 | 7.3 | -0.8 | 6.0 |
| services | 7.0 | 6.8 | +0.2 | 5.5 |
| how it works | 7.0 | 8.1 | **-1.1** | 6.5 |
| media | 6.5 | 7.8 | **-1.3** | 5.5 |
| trust | 7.0 | 7.7 | -0.7 | 7.0 |
| reviews | 7.0 | 6.5 | +0.5 | 5.0 |
| business | 7.5 | 7.0 | +0.5 | 7.0 |
| FAQ | 8.0 | 7.0 | +1.0 | 7.0 |
| footer | 7.5 | 7.1 | +0.4 | 7.5 |
| **page** | **7.11** | **7.36** | **-0.25** | 6.33 (refs 7.23) |

Judge i scored page i; its reference average is within 0.13 of mine, so page j's gains (services, reviews, media) are real.

**Can you tell it's the weaker page?** Not against the whole pool. HX (7.11) ties Uber and Thumbtack and beats DoorDash, TaskRabbit, Opendoor, Chime, Angi and Bark. Against Stripe, Ramp, Mercury, Linear, Wise and Apple (7.7 to 8.5), yes. Two sections give it away:

- **How it works:** flat, single-grey UI cards with dead space.
- **Media:** a dead band above the footage, frames that look generated, and a weak phone crop.

The FAQ, business band and footer match or beat every reference.

## 10 changes, ranked

1. **Media.**
   - Change `.people` top padding from `--sec-l` to `--sec-s` (96px).
   - Dock the "Proof photos sent" chip to the inset's top edge, and move the inset to 48px from the corner.
   - On phone, end the 320px frame with 56px of canvas and rounded bottom corners, and add two 120px thumbnails where the inset was.
2. **How it works.**
   - Use two surface values: step cards at #121018, UI cards at #24202e with `--lift`.
   - Set the numerals at 64px in the display face.
   - Top-align step 3's copy instead of centering it vertically.
   - Shrink step 2 so the quote card fills it (about 120px is empty now).
3. **Phone hero.**
   - Cap the photo at 280px. Let the quote card overlap only its bottom 64px; right now it covers about 80% of the photo.
4. **Desktop hero.**
   - Change the 4px violet photo frame to 1px `--line-strong`.
   - Put "Try the demo" on its own line so the chip row stops wrapping unevenly.
   - Keep the quote card at least 40px above the section edge.
5. **Reviews.**
   - Close the gap in the left column: give `.nd-biz` a 32px top margin instead of `auto`.
   - Separate the cards: add a 2px violet rule on the quotes and 40px tinted initials avatars, so they stop reading as identical grey slabs.
6. **Trust.**
   - Move the "Insured business" chip away from the subjects' feet to the top right, 24px in.
   - On phone, give the photo 240px of height and keep only one chip.
7. **Services.**
   - Cut the empty band of about 100px above the heading.
   - Make the first tile two columns wide so the grid has a lead.
8. **Business.**
   - Match the photo inset (24px) to the text inset (56px), or bleed the photo to the panel edge.
   - Close the gap of about 150px between the CTA and the steps.
   - On phone, use a 20px photo gutter.
9. **Footer.**
   - Cut the dead band under the scene by about 80px.
   - On phone, Blog and Contact sit in an unlabeled second column: label it or make it one list.
   - Add a third link to Businesses.
10. **System.** Use one section top-padding token everywhere. The dead bands at section tops (media, services, how it works) are the most visible rhythm flaw.

Changes 1 to 5 put the page at about 7.4, level with the references.

## What code cannot fix

- **Photography and footage.** The gutter, pressure-wash, paint, trust and workshop frames read as generated or staged: even light, idealized subjects, softness. Cost: **about -0.5 to -0.8** across hero, media, trust and business.
- **Character illustration.** The figures are consistent, but they look like generic 3D AI art next to Airtasker's custom drawing. Cost: **about -0.5** on services.
- **Product depth.** The product is a chat, a quote card and a tracker, against Stripe, Ramp and Mercury's full dashboards. Cost: **about -0.5 to -1.0** on how it works.
- **Proof volume.** "29 recommendations" can't match "4.9 from 15M reviews". Cost: **about -0.5** on reviews and trust.

With code fixes alone, the page tops out at about 7.4 to 7.5. A real shoot and commissioned illustration would add another 0.5 to 0.7.
