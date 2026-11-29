# Judge N: north-star-v2/n verdict

I captured `n/index.html?poster` at 1440 and 390, served from the vault root (fonts loaded, posters frozen, Nextdoor B and header B). There are 108 images, 18 of them HX. I wrote `scores.tsv` before opening the key.

**Caveats.** The brief says `l` in one place, but this round is `n`, so HX means n. The test is not fully blind: I took the captures, and they show the HustleXP name. The services capture cuts 13px where the last card row overflows its section, which visitors don't see.

## Scores (desktop/phone; a site's crops separated by commas)

| section | site | score |
|---|---|---|
| hero | **HX** | **7/7** |
|  | uber | 8/7, ext 8 |
|  | thumbtack | 8/8 |
|  | airtasker | 8/7 |
|  | doordash | 8/6, ext 8 |
|  | moov ext | 7 |
| services | **HX** | **7/8** |
|  | thumbtack | 8/6 |
|  | flowform ext | 8 |
|  | uber | 7/6, ext 7 |
|  | taskrabbit | 7/6 |
|  | pin7 ext | 7 |
|  | angi | 6/5 |
| how it works | **HX** | **7/7** |
|  | ramp | 9,9/8 |
|  | mercury | 9,9/6 |
|  | stripe | 9,8,8/8 |
|  | linear | 9,8/7 |
|  | airtasker | 7,7,7/7,7,7 |
| trust | **HX** | **7/6** |
|  | wise | 9,9/9 |
|  | mercury | 9/8 |
|  | doordash ext | 8 |
|  | airtasker ext | 8 |
|  | thumbtack | 7/6 |
|  | bark | 5/4 |
| Nextdoor/reviews | **HX** | **6/7** |
|  | opendoor | 8/7 |
|  | wise | 8/7 |
|  | chime | 7/6 |
| media band | **HX** | **6/7** |
|  | apple | 9/8 |
|  | square | 8/8 |
|  | figma | 8/6 |
| businesses | **HX** | **8/7** |
|  | airtasker ext | 8 |
|  | uber | 7/7 |
|  | thumbtack | 7/7 |
|  | doordash | 7/7 |
|  | square | 7/6 |
| FAQ | **HX** | **8/8** |
|  | wise | 7,7/7 |
|  | ramp | 7/7 |
|  | stripe | 7/6 |
| footer | **HX** | **8/7** |
|  | moov | 8/7 |
|  | linear | 8/7 |
|  | pinverst ext | 8 |
|  | mercury | 7/7 |
|  | stripe | 7,7/6 |

## HX against the references

| section | HX | ref avg | gap | judge L2's HX (page l) |
|---|---|---|---|---|
| hero | 7.0 | 7.55 | -0.55 | 7.5 |
| services | 7.5 | 6.64 | +0.86 | 7.0 |
| how it works | 7.0 | 7.84 | -0.84 | 7.25 |
| trust | 6.5 | 7.45 | -0.95 | 7.0 |
| reviews | 6.5 | 7.17 | -0.67 | 6.25 |
| media | 6.5 | 7.83 | **-1.33** | 6.0 |
| businesses | 7.5 | 7.00 | +0.50 | 7.25 |
| FAQ | 8.0 | 6.86 | +1.14 | 7.25 |
| footer | 7.5 | 7.20 | +0.30 | 7.5 |
| **page** | **7.11** | **7.33** | **-0.22** | 7.00 (gap +0.03) |

My reference average is 0.36 above L2's, so compare gaps. The trust captures are byte-identical to L2's, so the 0.5 drop there is judge noise; treat ±0.5 per section as noise. Beyond that, services, FAQ and media rose. Hero fell: I marked down the gradient word and the seven-item left column.

**Distinguishable as the weaker page?** Across the pool, no: HX ranks 16th of 22 sites, level with Uber and Thumbtack. Its phone layouts average 7.11, against 6.78 for the references. On desktop, yes: 7.11 against 7.70. On desktop it is last in media and reviews, tied last of 13 in how it works, and tied 6th of 8 in trust. There the leaders show drawn evidence and controlled imagery; HX shows staged photos and plain dark boxes. It ranks first or tied-first in FAQ, businesses and footer.

## 10 changes, ranked by lift on the weakest scores

1. **Media band (6 desktop).**
   - The 1280×720 poster fills a 1344×756 frame (2.1× on retina). Make the frame 896×504, with two 432×243 stills stacked beside it.
   - Crop the stills to hands at `object-position: 50% 75%`; the fence and paint stills cut off heads.
   - Add a 13px job-and-town caption and a visible 44px pause control.
2. **Reviews (6 desktop).**
   - The 664×327 cards are uneven: Julie's quote fills 87 of 191px, and the other card holds two Dennis W. quotes.
   - Make Julie's card 2/3 wide, at 32px Geist with a 40px initials avatar. The 1/3 card reads "Dennis W., 2 recommendations".
   - Replace the header's three proof items, which repeat the trust section, with a 72px "29" and a Nextdoor badge.
3. **Trust (7/6).**
   - Phone: the 355×240 crop at `62% 40%` cuts both people at the neck, under a 241×50 badge. Use 355×266 at `50% 20%`, with the badge overlapping the photo's bottom edge by 16px.
   - Desktop: stack both 54px badges at bottom-left, off the heads.
   - Add a drawn insurance-proof card (business, insurer, coverage, verified date) on the photo-panel seam.
4. **Hero (7/7).**
   - Make "handled." solid violet, not a gradient.
   - Drop the area line and make the fee line a 13px helper.
   - Phone: the chip row overflows, which pushes "Try the demo" to x=570, off screen. Wrap the chips 2×2 with the link below, and hide the price rows (about -150px from 1,194px).
5. **How it works (7/7).**
   - Remove the fill and border from the 777×648 and 551×648 tiles, and give the UI shots a 1px `rgba(255,255,255,.08)` border and a `0 24px 48px` shadow.
   - Move "Try the demo" into the header row as a button.
   - Phone: cut the chat to two exchanges (the section is 1,985px).
6. **Services (7 desktop).** The 891×296 feature card has 420px of right padding. Fill it with a request row from the demo. Add 24px contact shadows under the characters, and put the "More services" chips at the top of their tile.
7. **One photo grade** for the hero, trust, workshop, proof and montage images: one curve plus 3% grain.
8. **Rhythm.** Every section is a near-black violet card with a 16px radius; give FAQ or reviews a full-bleed `#121017` band.
9. **Businesses.**
   - Re-aim the photo so the hands clear the request card.
   - Cut the empty 96px above the panel to 56px.
   - Phone: cap the photo at 180px (the panel is 1,241px).
10. **Phone footer.** Pair the lone Company column with Legal, and keep the 44px rows.

Changes 1 to 4 bring the page to about 7.4; all ten, to about 7.5.

## What code cannot fix

- **Footage and photography** (-1.0 on media; -0.5 each on hero and trust; -0.25 on businesses). The montage master is only 1280×720. The gutter, driveway, workshop and room images look generated and staged.
- **Characters** (-0.5 on services). They exist only as 320px files, shown at 222–304px, so they are soft on retina. They are also generic 3D mascots, and need a 640px re-render or commissioned illustration.
- **Proof volume** (-0.5 on reviews): 29 recommendations, two visible reviewers.
- **Product depth** (-0.5 on how it works): a chat, a quote and a tracker, against Stripe's and Ramp's dashboards.
- **Brand** (-0.25 page-wide): violet, Geist and near-black are competent but not ownable.

Code tops out near 7.5; real assets would add about 0.5.
