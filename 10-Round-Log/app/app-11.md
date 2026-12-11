# App-11: live, deep, precise (2026-12-10)

**Founder on App-10:** 7.5/10, "better". He asked what would enhance it and for references, then: "Yep execute all of it". All five suggestions were built behind an "App-11 additions" switch.

1. **Live Activity / Dynamic Island** (new "Lock screen" screen).
   - Reference: Uber's Live Activity (WWDC 2022, Uber engineering blog).
   - Five states, tapped through in turn: on the way, working, proof in, completion code, job complete. The completion code shows on the lock screen.
   - The Dynamic Island shows the breathing point plus the ETA, state or code in mono.
   - The progress bar head is the breathing point. It fills with the iridescent colours on completion (a win).
   - **Data caveat:** "on the way" and the ETA need live business location or check-in data, which the app may not have. Flag for Martin.
2. **3D map:** the night-violet map plane tilts away (perspective 620px, 52°) with a horizon fog. A lavender light trail runs along the route to the breathing pin, which is projected into screen space and stays upright.
3. **Mono data accents (Geist Mono):** step counter (uppercase), map chip times, completion code, and Live Activity times, code and ETA. Body text stays Manrope.
   - Reference: Nothing OS pairing Geist with Geist Mono, mono used deliberately and only for data.
   - All text stays at 15px or larger.
4. **Reactive glass:**
   - a highlight that follows the finger;
   - stretch on press (scale 1.08 × 0.94, spring back);
   - a lavender rim while held;
   - the action bar segments squish and tint.
5. **Live shimmer:** a lavender light runs around the map chip's edge while the job is live and stops when it's done. It is a status cue, not a rising light, so the light rule holds.

**Fixes:**
- Weekday labels were wrong since App-3 (Wed Dec 10 / Thu Dec 11 / Sat Dec 13 in 2026). They are now Thu Dec 10 / Fri Dec 11 / Sun Dec 13, and the lock screen reads Friday, December 11.
- The Live Activity time collided with the large-title class.
- The status-bar clock is hidden on the lock screen.

**Checks:** task, proof and code at 393×852; all five lock states; the framed lock screen with the island; no console errors.
