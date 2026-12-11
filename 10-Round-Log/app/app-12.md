# App-12: fixing the weakest areas (2026-12-10)

**Founder:** asked for the weakest areas, then for the references that fix them, then: "yep now execute all of it".

**References used:**
- **Business identity:** Airbnb host profile (verified month and year, Host Passport).
- **Live waiting:** Uber's matching pulse and Just Eat's tracking redesign (ETA and updates at the core).
- **Map:** Mapbox Standard with the night preset and a custom LUT theme. This is engineering, so it went into a note for Martin.
- **Proposal:** the Apple Pay sheet (one total, nothing repeated).
- **Timeline:** Shop app order tracking.
- **States:** Revolut and Apple Wallet transaction detail.

**Built:**
1. **"Who's coming" business card** on the proposal.
   - Logo slot, name (anonymous until payment), and "Yard cleanup · Redmond area".
   - Fact chips: ID verified · Nov 2026, WA business licence on file, Insured, On HustleXP since Oct 2026.
   - "The legal name is shown before you pay."
   - All facts are placeholders until the data exists; no ratings.
   - On the task, the business row shows the revealed name and its facts.
2. **Live request wait.**
   - A radar card with the breathing point and live updates in mono: sent, then quote received with HustleXP checking it, then quote ready. Tap to step through.
   - When the quote is ready, the title becomes "Your quote is ready" and the primary button reads "See your quote".
   - Share, Contact support and Delete are now open rows, so no filled boxes are left.
3. **Proposal cleanup.**
   - One amount ("Total, including tax"); the duplicate Total row is gone.
   - The first-job saving appears once, on the fee row (struck $9.00 → $0.00, "First job").
   - "Valid until Sat, Dec 12 · 5:00 PM" sits under the amount in mono.
   - The window reads Thu, Dec 10 – Sun, Dec 13.
4. **Task timeline.**
   - Replaces "Activity · 4 updates": quote accepted, paid, scheduled, on the way, proof sent, confirmed. Times are in mono, and the latest item has the breathing point.
   - New "On the way" state (demo step).
   - The light trail and route show only while on the way.
5. **Quote states (switch):**
   - **In review:** shimmering price placeholder, "HustleXP is checking this quote", and "Choose a date" greyed with "Available after HustleXP's review".
   - **Withdrawn:** greyed amount and details, and "See other quotes".
   - **Refunded:** a −$132.12 refund line, "Your bank decides when the refund shows", and "Back to requests".
6. **Smaller fixes:**
   - The task panel starts higher on small phones.
   - A stronger fade under the bottom button.
   - En dash in the map chip.
   - The map chip is anchored above the pin by measured height.

**Bug caught:** the new request card's class `.live` clashed with the map chip's live class, pushing the chip over the pin. Renamed to `.lcard`.

**For Martin:** Project doc `claude/app-revamp-martin-map-and-data.md` covers:
- Mapbox Standard;
- the business facts we need;
- on-the-way and arrival-time data;
- timeline events;
- quote states;
- the Live Activity target;
- native glass.

**Checks:**
- request (three updates), proposal (ready, scrolled, review, withdrawn, refunded), task (scheduled, on the way, timeline) at 393×852;
- proof on 375×667;
- no console errors.
