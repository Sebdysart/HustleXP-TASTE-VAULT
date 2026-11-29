# Blind judge, north-star-v2/i: verdict

108 images, scored blind by section in random order. Per-image reasons are in `scores.tsv`. HX = HustleXP page i (1440/390). Refs are 1440/500 crops (phone scaled to 390) or external shots (ext). The first capture missed `../../../assets` (characters, Manrope). I re-captured from the vault root before scoring HX.

## Scores (desktop / phone)

| section | site | score |
|---|---|---|
| hero | **HX** | **6 / 6** |
| hero | thumbtack; uber; airtasker | 8/7; 8/7; 8/7 |
| hero | doordash; uber ext; doordash ext; moov ext | 7/5; 7; 7; 8 |
| services | **HX** | **6 / 5** |
| services | thumbtack; uber; taskrabbit; angi | 8/7; 7/6; 7/6; 5/4 |
| services | uber ext; flowform ext; pin7 ext | 7; 8; 8 |
| how it works | **HX** | **7 / 6** |
| how it works | stripe (x3); ramp (x2); mercury (x2); linear (x2) | 9,9,9/8; 9,9/8; 9,9/7; 9,8/8 |
| how it works | airtasker (x3 / x3) | 7,7,7 / 7,7,7 |
| media | **HX** | **6 / 5** |
| media | apple; figma; square | 9/8; 8/6; 8/7 |
| trust | **HX** | **7 / 7** |
| trust | wise (x2); mercury; thumbtack; bark | 9,9/8; 9/8; 7/6; 5/4 |
| trust | airtasker ext; doordash ext | 8; 7 |
| reviews (Nextdoor/strips) | **HX** | **5 / 5** |
| reviews | wise; opendoor; chime | 8/7; 7/6; 6/6 |
| businesses | **HX** | **7 / 7** |
| businesses | uber; thumbtack; square; doordash; airtasker ext | 7/7; 7/7; 7/7; 6/6; 7 |
| FAQ | **HX** | **7 / 7** |
| FAQ | wise (x2); ramp; stripe | 7,7/7; 7/7; 7/7 |
| footer | **HX** | **8 / 7** |
| footer | linear; stripe (x2); mercury; moov; pinverst ext | 8/7; 7,7/6; 7/7; 7/7; 7 |

## HustleXP against the references

| section | HX | refs | gap |
|---|---|---|---|
| hero | 6.0 | 7.2 | -1.2 |
| services | 5.5 | 6.6 | -1.1 |
| how it works | 6.5 | 8.1 | -1.6 |
| media band | 5.5 | 7.7 | **-2.2** |
| trust | 7.0 | 7.3 | -0.3 |
| Nextdoor | 5.0 | 6.7 | **-1.7** |
| businesses | 7.0 | 6.8 | +0.2 |
| FAQ | 7.0 | 7.0 | 0 |
| footer | 7.5 | 7.0 | +0.5 |
| **page** | **6.33** | **7.23** | **-0.9** |

**Can you tell it's the weaker page on craft alone?** Against Stripe, Ramp, Linear, Mercury and Wise (7.7 to 8.0), yes. Against the marketplace peers, mostly no. Thumbtack, Uber and Airtasker average 7.0 to 7.2, DoorDash ties it at 6.33, and Angi, Bark and Chime score below it. Its footer, FAQ, business band and trust section match anything in the pool. Four sections give it away: the media band, the Nextdoor feed, the services tiles and the cluttered hero collage. It is also weaker on phone than at 1440.

## The 10 changes that would most raise the weakest scores, ranked

1. **Media band.** Make `.ppl-main` full width at about 600px tall. Move the inset inside the frame (320×400, 32px from the bottom-right) so it stops overhanging the frame and the section. On phone, drop the inset or stack it as a 2-up. Move the "Proof photos sent" pill off the subject.
2. **Nextdoor.** Fill the empty left column: a 120px "29", the Nextdoor mark and the neighborhoods. Or run the reviews as a 3-column grid under the heading. Show the business footer once instead of per card, cut the four identical chips, and don't show one reviewer twice. On phone, use a snap carousel of 300px cards instead of 1300px of stacking.
3. **Hero.** Use one composed object: a photo of about 560×640 with a single quote card overlapping its lower-left. Move the chat to how-it-works. Keep the card inside the section, and thin or drop the purple slab.
4. **Services.** Use tiles of about 150px, or figures of about 220px, so the art fills the empty right half. Set the same x anchor and crop for every figure, and add a subtle top light. On phone, use figures of about 96px with more contrast and one-line labels.
5. **How-it-works depth.** Give the step card and the UI card two distinct surface values plus one shadow. Set step numerals at 48px in the display face. Centre the step-2 quote and fill the empty step-3 panel.
6. **How-it-works on phone.** Remove the card-in-card nesting and put the UI directly on the canvas. That saves about 500px.
7. **Phone hero.** Bring it from 1625px down to about 1100px: drop the second chip row and the service-area lines, and show the quote card alone.
8. **Trust.** Raise the pill sublines from about 11px to 13px, and either match the photo's 8px inset on the copy side or bleed the photo to the edge.
9. **Business slab.** Fill the empty lower-left with stats or steps. Use a violet-to-#1a1033 gradient instead of a flat saturated field.
10. **FAQ support card.** Raise the body text from 14px grey to 16px `--ink-muted`.

Changes 1 to 4 would bring those sections to about 6.5 to 7, and the page to about 6.9.

## What can't be fixed with code

- **Photography and footage.** The gutter, pressure-wash, paint, workshop and trust images read as generated: spotless moss, uniform overcast light, idealized faces. Commissioned shoots of real Eastside jobs are what separate Thumbtack's and Apple's imagery from this. **About -0.5 to -1.0** across hero, media, trust and business, most of it in the media band.
- **Illustration.** The 3D characters are competent but toy-like next to Airtasker's custom lettering and drawn overlays. Fixing this means commissioning an illustration or lettering system. **About -0.5** on services.
- **Proof volume.** 29 recommendations, with one reviewer repeated, can't read as strongly as "4.9 from 15M reviews" however they're laid out. **About -0.5** on reviews until the numbers grow.
- **Product depth.** HustleXP's product is a chat plus a quote card, while Stripe, Ramp and Mercury draw full dashboards. How-it-works tops out near 7.5 to 8.

With code fixes only, the ceiling is about 7.0. Real photography and illustration would add another 0.5 to 0.8, which would match the fintech refs everywhere except how-it-works.
