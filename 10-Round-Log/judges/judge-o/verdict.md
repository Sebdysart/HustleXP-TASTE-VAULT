# Judge O: north-star-v2/o verdict

I captured `o/index.html?poster` at 1440 and 390 from the vault root: both fonts loaded, nothing missing, no switch, Merged variant. The hero is captured at rest (Quote) and at Done, via the stepper. The reviews image is the proof row cropped from the trust capture. The pool has 89 images, 18 HX. How it works references were dropped: no HX section matches them. I wrote `scores.tsv` before opening `key.json`, and read judge N's verdict afterwards.

**Caveat.** The test is not blind: the captures show the HustleXP name.

## Scores (desktop/phone; a site's crops separated by commas)

| section | site | score |
|---|---|---|
| hero | **HX rest; HX Done** | **7/7; 6/6** |
| | airtasker 8/8; doordash 8/7, ext 8; thumbtack 8/7; uber 8/7, ext 7; moov ext 6 | |
| services | **HX** | **7/7** |
| | thumbtack 8/7; uber 7/7, ext 8; flowform ext 8; taskrabbit 7/7; pin7 ext 7; angi 6/6 | |
| trust | **HX** | **7/7** |
| | wise 9,9/9; mercury 9/8; thumbtack 8/6; doordash ext 8; airtasker ext 8; bark 5/5 | |
| reviews | **HX proof row** | **6/7** |
| | opendoor 8/7; wise 8/7; chime 7/6 | |
| media | **HX** | **6/7** |
| | apple 9/8; square 8/7; figma 8/6 | |
| business | **HX** | **8/8** |
| | airtasker ext 8; doordash 7/7; thumbtack 7/7; uber 7/7; square 7/6 | |
| FAQ | **HX** | **8/8** |
| | wise 8,7/8; stripe 8/7; ramp 7/7 | |
| footer | **HX** | **8/7** |
| | linear 8/7; moov 8/7; pinverst ext 8; mercury 7/7; stripe 7,7/6 | |

## HX against the references, and judge N

| section | HX | ref avg | gap | judge N's HX |
|---|---|---|---|---|
| hero | 6.5 (rest 7.0) | 7.45 | -0.95 (rest -0.45) | 7.0 |
| services | 7.0 | 7.09 | -0.09 | 7.5 |
| trust | 7.0 | 7.64 | -0.64 | 6.5 |
| reviews | 6.5 | 7.17 | -0.67 | 6.5 |
| media | 6.5 | 7.67 | **-1.17** | 6.5 |
| business | 8.0 | 7.00 | +1.00 | 7.5 |
| FAQ | 8.0 | 7.43 | +0.57 | 8.0 |
| footer | 7.5 | 7.20 | +0.30 | 7.5 |
| **page** | **7.06** (7.19 without Done) | **7.32** | -0.27 (-0.13) | 7.11, gap -0.22 |

N also scored How it works 7.0 (gap -0.84). Every move against N is within ±0.5 noise. Trust on phone rose; its photo crop is now 355×266 at `50% 20%`, as N asked.

The page is 21.7% shorter at 1440 (6,385 vs 8,153px) and 26.2% at 390. No section paid for the cut; dropping How it works narrowed the gap.

**Distinguishable as the weaker page?** Across the pool, no: HX ranks 12th of 22 sites. Its phone captures average 7.11 against the references' 6.93. On desktop, yes: 7.0 against 7.6. There it is last in media and reviews, 7th of 8 in trust, and second-last in hero (Done). There references show real photography or drawn proof; HX shows staged photos and thin rows. It is first or tied-first in business, FAQ and footer.

## 10 changes, ranked

1. **Done stage (6/6).** The 362×229 proof photo is a crop of the gutter clip beside it. Use two 175×118 Before/After thumbnails, then two ruled rows in the quote's style: "Paid $193.50" and "Proof photos 2".
2. **Media (6 desktop).** The 1280×720 poster fills 1344×756, so it is soft at 2×.
   - Make the frame 864×486. Stack the stills beside it at 456×150, cropped to hands and tools (`object-position: 50% 70%`, the fence on its boards).
   - Give each still a 13px job and town caption.
   - This saves about 530px.
3. **Proof row (6 desktop).** The quote fills 619 of its 1009px. Make three columns: the count, Julie's quote, and Dennis W.'s "10/10" with its date. Set "29" at 56px Geist.
4. **Trust (7 desktop).** The two photo chips repeat two promises. Replace them with one drawn 280×120 insurance card (business, "Insurance on file", date checked) across the photo/panel seam.
5. **Hero at rest (7).**
   - Bottom-align the 400×516 card with the photo, at y=737.
   - Solid-violet "handled."
   - Merge the fee and area lines into one 14px line, and drop "Try the demo", since the stepper is the demo.
6. **Phone hero (7; Done 6).** At 1,169px it is too tall: cut the photo from 358×240 to 358×160 so the price shows in the first screen.
7. **Services (7/7).**
   - The 222px renovator is sliced by its 224px card while the others stand whole. Inset every figure 16px.
   - Put the chips 16px under "More services".
   - Fill the lead card's empty 420px with a request row.
8. **Phone proof row (7).** Raise the count from 24px to 40px, and add the second quote as a swipe card.
9. **Phone footer (7).** Pair the lone Company column with Privacy and Terms.
10. **Rhythm.** Every section is a violet-black rounded panel; make media or FAQ a full-bleed `#121017` band.

Changes 1 to 5 bring the page to about 7.4, and all ten to about 7.5.

## What code cannot fix

- **Footage and photography** (-1.0 media, -0.5 hero, -0.5 trust, -0.25 business). The montage master is 1280×720 and the hero clip 720×900. The driveway, workshop and gutter images look staged or generated.
- **A real gutter "after" shot** (-0.5 on Done). None exists: `proof-g.webp` is the bookshelf.
- **Characters** (-0.5 services). The 320px files are shown at 222–304px, soft on retina, and are generic 3D mascots.
- **Proof volume** (-0.5 reviews): 29 recommendations and two named reviewers, with no logos, avatars or ratings allowed.
- **Brand** (-0.25 page): violet, Geist and near-black are competent but not ownable.

Code tops out near 7.5; real footage and proof assets would add about 0.5.
