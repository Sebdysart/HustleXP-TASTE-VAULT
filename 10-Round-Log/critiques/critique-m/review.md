# Round M critique, plus suggestions for the next review form

After against `?compare=before`, at 1440 and 390 (plus 768–1280 and 360). Images: `side-*.png`. The builder's report shows Before matching round L at 0.000%.

## 1. The changes

| Change | Verdict | Finding, fix |
|---|---|---|
| "handled." gradient | **Fix** | No banding; every stop holds at least 3.5:1. But the 2.5% bevel stop (#C673FB) cuts a light slash through the "e", and the hard stops stair-step at 1x. **Fix:** `linear-gradient(116deg, #6a3aff 0%, #7242ff 37.7%, #9a37fb 38.3%, #a849fb 73.7%, #e4b2fa 74.3%, #efcbfc 100%)`: no bevel, a 0.6% ramp at each seam (side-handled, Fix A). |
| "Quote chosen" | **Fix** | It matches the "Describe your task" button's weight in the same viewport, so it reads as a second CTA. "Payment comes next" at 94% white flattens the hierarchy. **Fix:** fill `linear-gradient(115deg, #3a0fc0, #5a1ad8 58%, #6a22e6)`, "Payment comes next" at 78% white (4.8:1) (side-quote-chosen). |
| "Quote reviewed" check | **Good** | Crisp at 1x to 3x. |
| Active step, stage bar | **Good** | Both fade to #E6B6FB, which looks like fading out, beside the #B69CFF "01". **Tweak:** end both at #C673FB. |
| No shine | **Good** | None of 23 hovered buttons animates; only border and shadow change. |
| Characters whole | **Fix** | Nothing is clipped at any width (round L: 13–27px). The renovator still looks cut: her art ends at the thighs. The tiles got emptier: the section is 80px taller at 1440, the gap above the "More services" chips grew from 43 to 71px, and House cleaning has 62px of headroom. **Fix:** third row back to 224px with the drywall figure at 196px; House cleaning `--fig: 290px` (side-services-suggested). |
| FAQ, footer heads and buttons | **Good** | They match the rest of the page. |
| Switch | **Fix** | It reads as a control in the locked minimal nav, and it sits 9–13px from its neighbours at 390 and 1024. **Fix:** show only the two buttons below 1100px, give it a 1px dashed edge, and hide it under `?poster` so baselines and judge captures leave it out (side-switch). |

## 2. Suggestions for the founder's form

Ranked by expected gain. Estimates are mine: founder score / judge section score.

1. **Brighter characters, then dashboard tiles.** *[Assets: brighter characters, including a full-length renovator]*
   Darken the service tiles to the dashboard tile (L* 9→3, now 15→8).
   *Why:* It closes your "cut off" note; the judge costs the mascots −0.5. Est. +0.3 / +0.3.
2. **Services type and chips.**
   Titles in Geist 560 at 24px (lead 30px) and 18/22px on phone; they are Manrope 600 now. Make "More services" 4×2 equal chips, the eighth a smoked "Describe your task" link.
   *Why:* The last display titles in Manrope, plus the judge's "half-empty" tile. Not locked. Est. +0.2 / +0.25.
3. **Media band, second beat.** *[Unlocks the people montage] [Assets: more montage clips]*
   Add three 430px-wide 16:9 stills from other jobs under the film. No captions, no pause button.
   *Why:* Media is the page's one large gap (6.0 vs 7.83 reference average). Est. +0.1 / +0.5.
4. **Nextdoor, fill the column.** *[Unlocks Nextdoor's layout; the "29" stays at 32px; no logo or avatars]*
   Move Dennis W.'s two quotes into the empty left column under the "29", and drop the second row.
   *Why:* The 320×483 column is mostly empty, and the section loses about 160px. A third reviewer needs *[more Nextdoor screenshots]*. Est. +0.1 / +0.25.
5. **One photo grade.** *[Unlocks image treatment in the hero, trust, business and How it works]*
   Apply `saturate(.9) contrast(1.05)` and crop toward hands and tools.
   *Why:* "Generated-looking imagery" is the judge's second giveaway. Est. +0.05 / +0.1–0.3 each.
6. **One tonal break.** *[Unlocks Nextdoor's background]*
   Put Nextdoor on a full-bleed #121017 band.
   *Why:* The judge's third giveaway is that every section is near-black. Est. +0.05 / +0.1 page-wide.
7. **Faucet clip.** *[Unlocks the hero clips] [Assets: new faucet clip]*
   Replace the tailgate shot with a real faucet clip, looped for at least 4.5s (2.8s now).
   *Why:* The chip promises a faucet and shows a truck. Judges see posters only. Est. +0.15 / 0.
