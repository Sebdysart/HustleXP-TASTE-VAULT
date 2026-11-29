# Round L gaps (critic, Round Protocol step 7)

Measured at 1440 and 390 (`shots/`, `scripts/`). No Mobbin tools were available, so Nextdoor is judged against Wise, Opendoor and Mercury. Images: `side-*.webp`.

**What holds L back.** Geist fixed the type. The rest is material:
- Surfaces run 6–10 L* lighter than the dashboard: service tile 14.6→8.2, hero card 17.8→10.2, request card 19.1→10.7, against the dashboard tile's 8.8→3.2.
- The business field is 33.8% saturated violet. The dashboard is 0% and sign-in is 5.1%.
- There are 12 corner facets; the dashboard uses one.
- The page has 10 radii; the dashboard has 4.

## Nav: 8.5/10 (live hustlexp.app)
Type, states, the 73px bar, the marks, the 40px button and the 390 menu all match live.
1. Width: L spans 1344px (brand at x48, button edge at x1392). Live is a centered 1180px bar (x158 to x1282). See "For Sebastian".

## Hero: 7/10 (Uber, product intake chat)
Geist at 88px/560/−0.04em reads Mercury.
1. The card changes material mid-demo: L* 3.4 during the chat, 15.9→10.2 in the quote state (Ranked #4).
2. Bubbles are solid #7B1AFB; the product's are #06050A wells with a #2E1759 edge (Ranked #5).
3. The loops ghost (Ranked #3).

## Trust: 7.5/10 (Mercury, Wise)
Closest to the dashboard (L* 10.2→5.6, ruled rows).
1. Radius 28 → 16 (Mercury about 10, dashboard 11–12).
2. Delete the corner facet (`.trust-in.facet`).
3. Head: 64px → 52px (Ranked #11).

## Nextdoor: 5.5/10 (Wise, Opendoor, Mercury)
The post UI is gone, but it became a widget: a 1344×599 card, a tonal cap, the mark in a well, a cap bar, a stage bar, three ruled columns.
1. Unbox it: remove the `.nd-panel` fill, border and shadow and the `.nd-cap` strip; sit it on the canvas under one wrap-wide 1px `--rule` (Mercury).
2. Make "29 recommendations on Nextdoor" the section's quiet head: Geist 560, 32px, left. Today it is 22px inside a cap and reads as a widget title.
3. The quote runs 1071px of 1342, which leaves about 270px dead on the right, and the name sits 44px below it. Fix: quote in 8/12 (about 880px) at 40px, with the attribution in the left 4/12, level with the quote's first line.
4. Dennis: two columns under one 1px rule. Remove the vertical rules and the 331px column that holds only his name.

## Services: 6.5/10 (Uber, dashboard tile)
1. The fill (L* 14.6→8.2) reads lavender-grey, not dashboard (8.8→3.2). Darkening it waits on brighter characters (Assets).
2. The `.svc-foot` rule stops at 49% of the tile (441 of 891px; 207 of 437px). Run it edge to edge or delete it.
3. This section alone has 7 facets. Delete `.svc::before` and `.svc-more::before`.
4. Titles are Manrope 22/600 next to Geist heads. Fix: Geist 560 at 24px, −0.02em (lead tile 30px).
5. At 390 the "More services" strip clips "Gutter cleaning". Wrap it to two rows.

## How it works: 7/10 (Mercury, dashboard instrument and task panel)
The tiles are on target (L* 6.9→2.9).
1. The 64px lavender numerals are the Airtasker step look. The dashboard puts "01" at 13px lavender beside its 2px bar. Fix: `.t-num` 600 13px Manrope, 0.06em tracking, reading "01/02/03"; the title (32px Geist) becomes the anchor.
2. The inner shots are lighter than their tile (L* about 18 on about 5). The dashboard nests darker: panel, then well. Apply the product's panel token to `.shot`.
3. Step 3 leaves a 318×250px empty column under its copy. Move the floating "Try the demo" into it.

## People: 7/10 (Square, Apple)
1. Remove the 10px tonal bezel (padding, background and border on `.ppl-frame`). Use one 16px-radius well with a 1px inner edge at 9% and `--under-lg`. Square shows one frame with nothing around it.
2. The hero's gutter worker repeats as shot 2 (Assets).

## Business: 5.5/10 (sign-in page, dashboard, Uber)
1. The flat #7B1AFB field is 33.8% of the section's pixels (38.6% at 390). Fix: give `.biz` the sign-in field, `linear-gradient(180deg, #100c28 0%, #18123d 45%, #2c2374 100%)` (sampled L* 4.8→20), and keep the 4% light sheet. Violet stays as marks.
2. Regression: CTA-to-field contrast fell from 6.2:1 (K.1's white pill) to 1.6:1 (the smoked pill on #7B1AFB). Fix 1 puts the smoked pill on the field it was designed for.
3. Step rules: 24% white → 9%. Steps column: 272 → 320px.

## FAQ and footer: locked, not scored
No regression. The footer changed 1.8% (1440) and 3.6% (390), from the type swap. The FAQ's 19% at 390 comes from a stale K.1 baseline that predates "gutter cleaning" in answer 1.

## Ranked: the 12 fixes that move the score most
1. **Business:** the sign-in field (Business 1–3).
2. **Nextdoor:** fixes 1–4 above.
3. **Hero loops.** Every clip ghosts for about 0.5s of each 2.5–2.8s cycle.
   - Sharpness drops 22–25% over the last 14 frames. Heads double in gutters frame 79, faucet 55 and cleaning 61.
   - The faucet's seam jump is 2.5× its median frame step.
   - Fix: loops of 4.5s or more (sources run 5.0–6.0s), a crossfade of 0.17s or less, windows re-picked with `loopfind.py`. For the cleaning dolly-in, hard-cut on the best-matching pose.
4. **One dashboard material:** the product's `--hx-panel-feature`, `linear-gradient(145deg, rgba(38,24,58,.82), #12101a 46%, #0c0b11)`, on `.surface`, `.req`, `.shot` and `.proof`. It ends the hero card's flip.
5. **Bubbles:** `.bubble { background: #08070c; border: 1px solid rgba(123,58,237,.35) }`.
6. **Facets:** 12 → 2 (keep the hero card and the request card).
7. **Radii:** `main > :not(.faq) { --r-card: 12px; --r-panel: 16px }`, wells 8px; pills stay.
8. **How it works:** How 1 and 3.
9. **Services:** Services 2, 4 and 5.
10. **Montage:** drop the bezel.
11. **Heads:** 64px → 52px at −0.03em, scoped to `main > :not(.faq) .sec-h`. Measured: Mercury 32px, Stripe 31, Uber 36, Linear 46, Ramp 48.
12. **Trust:** radius 16, no facet.

## For Sebastian
- **Nav width (locked: "match live").** Live is a centered 1180px bar; L spans the 1344px page. Matching moves the brand from x48 to x158, off the page's left edge. Narrowing the page to 1180 would change the locked FAQ and footer. Your call: match live, or keep the nav aligned with the page.
- **The "29".** The Opendoor and Wise references make the number the anchor. Brief L dropped the giant "29"; Nextdoor 2 sets it at 32px. Do you want it larger, still without post UI?
- **Round K candidates this touches:** the 64px heads (fix 11), the 64px numerals and the lifted UI cards (fix 8 and How 2). They still need your verdict.
- **Violet (theme lock).** Fix 1 keeps #7B1AFB, just not as a 1344×948 fill.
- **Radii.** After fix 7, the locked FAQ card and footer stay at 20 and 28.

## Assets
- **Characters:** the brighter re-renders, before the service tiles can drop to dashboard values.
- **Faucet clip:** "Fix a faucet" plays a man at a truck tailgate.
- **Cleaning clip:** one with a locked-off camera. The walk-up dolly can't loop without ghosting.
- **Montage:** 2–3 more founder clips, so the montage stops repeating hero footage (the gutters, arrive and walk-up shots).
- **`NEXTDOOR_URL`:** it is empty, so "Recommended on Nextdoor" isn't a link.
- **Mobbin access:** no customer-quote reference in the vault.
