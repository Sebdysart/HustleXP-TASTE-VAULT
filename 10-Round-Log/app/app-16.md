# App-16: reference pass on the five weakest areas (2026-12-10)

**Founder:** "send me the worst areas UI wise send screenshots then up the worse areas up against top notch refernces", then, after seeing them: "wow theres a big difference execute until we match refrence caliber".

**Images:**
- `img/hustlexp-worst-areas-app15.png`: the five weakest areas.
- `img/hustlexp-app15-vs-app16.png`: before and after.

| # | Area | Reference | Built |
|---|---|---|---|
| 1 | Pay to book sheet | Apple Pay confirm sheet | Merchant row (tile, name, day · date · window); short rows; "Platform fee · first job free" with the strike; a large Total under a rule; Pay $132.12; "🔒 HustleXP holds your payment until you confirm the work". The developer note is gone. |
| 2 | Date picker | Resy / OpenTable slot picker (image search missed; pattern described) | "When should they come?"; four day tiles (Thu 10, Fri 11, Sat 12 unavailable, Sun 13) with availability dots; picking a day shows its arrival-window chip; Continue slides in only after a pick (no dead grey button). |
| 3 | Request screen | Apple Wallet order tracking | Full-bleed hero of the customer's photo with the status title over it ("Your photo · 2" caption). Delete moves to More with a confirmation sheet (red "Delete request", "Keep request"; copy says it can't be undone). |
| 4 | Business identity | Thumbtack pro profile | Category tile (leaf) with a lavender verified badge, name, "Yard cleanup · Redmond area", credential badges (ID verified, Licensed, Insured), and an "About this business" link to the rest. The task row uses the small tile. Placeholders until logos and data exist. |
| 5 | Map | Apple Maps dark | Rotated street grid with city blocks, extruded buildings, a park and water, street labels (Example Ave NE, NE 84th St), the house outlined at the pin, and a route along the streets. Production is still Mapbox Standard night. |
| — | Lock screen | — | The flashlight and camera buttons now have icons. |

**Switch:** Reference pass on (App-16) / off (App-15).

**Checks:**
- request, More, then the delete confirmation;
- proposal;
- date picker before and after a pick;
- pay sheet, then processing, then paid (completes);
- task on the way;
- lock screen;
- no console errors.

**Fix:** the verified badge was unstyled outside the old avatar class.
