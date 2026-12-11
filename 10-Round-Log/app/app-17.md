# App-17: second reference pass (2026-12-10)

**Founder:** asked for screenshots of the weakest areas (`img/hustlexp-weakest-areas-app16.png`), then for references with screenshots, then: "yep execute".

**Before and after:** `img/hustlexp-app16-vs-app17.png`.

| # | Area | Reference | Built |
|---|---|---|---|
| 1 | After paying | Airbnb reservation confirmed | A new "You're booked" screen after the pay moment. It has a check, the day · date · window, a business card, a "$132.12 paid · HustleXP holds it until you confirm the work" card, three "What happens next" steps, a View task button and an "Add to calendar" link. It no longer drops back onto the proposal. |
| 2 | Scheduled task, date repeated 4× | Uber Reserve | The title is the date and window, said once. The body says you'll be notified when they're on the way. The map chip reads "Your address", and the timeline item is "Booked · 4:12 PM". |
| 3 | Quote in review | Airbnb request-pending (search missed; pattern described) | A calm status card (radar point, "HustleXP is checking this quote", "We'll notify you"), then the job. No fake price box and no dead greyed button. |
| 4 | Request, empty bottom | Thumbtack "what happens next" (partial hit) | Three "What happens next" steps (quotes arrive, you choose, pay to book with funds held) and a tip card: "Add a photo of the front yard · More photos help businesses quote accurately". |
| 5 | Code panel, name mismatch | Uber PIN verification | "Your code" with six digit boxes (3+3) and "Share it with Example Yard Co. only if the work matches. It releases your payment." The waiting line reads "Waiting for Example Yard Co." The collapse-to-disc completion still works. |
| 6 | Map, game-board look | Uber dark mode (mood references only) | Quieter, darker blocks, thinner roads, irregular block sizes, fewer buildings, one label. Production is still Mapbox. |

**Switch:** Second reference pass on (App-17) / off (App-16).

**Checks:**
- the full pay flow lands on Booked, then View task leads to the scheduled task;
- review state; request scrolled; code sheet, then collapse, then complete; map on the way;
- no console errors.
