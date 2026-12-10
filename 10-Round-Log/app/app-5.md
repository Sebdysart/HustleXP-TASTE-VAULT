# App-5: pay processing moment (2026-12-09)

**Founder on App-4:** 7/10. Look: HustleXP. Keep: night-violet map, and the request screen as in App-4. Mirror ("You asked / They did"): "KEep them". Pay: "the rising light at pay should mimic this processing animation 7 seconds to 8.5 seconds it should stay contained within the pay to book borders sections and blend in well with what we currently have, you can change the colors". Reference: Charles Postiaux, "Lift to pay" (x.com/PostiauxCharles/status/2128443326667878645), 6.0–8.7 s.

**What the reference does (studied frame by frame):**
1. The sheet content clears.
2. A glowing point appears with "Sending $X to Name".
3. A light runs inside the sheet's edge, top first, then all around.
4. The light gathers at the bottom edge while the point becomes a solid disc with a spinner and the amount counts up (cents greyed).
5. A check appears, "Paid to Name" and the date, and the glow fades.

**Build:** everything is inside the white Pay to book panel. The panel keeps its height and nothing spills out. Colours come from the mark:
- the point is a white core with lilac and violet halos;
- the edge light is violet and lavender;
- the disc is near-black #0B0C0E, matching our dark pay pill;
- the business name is #6D28D9 (contrast about 7:1 on white).

Timeline in ms:
- 0–260: the panel content fades;
- 150–520: the point appears and breathes;
- 380–1250: the edge light flows from the top and wraps the panel;
- 1350–2050: the edge light gathers at the bottom;
- 1550: the disc and spinner appear, and the amount counts up from 0 to $132.12 (1650–2300);
- 2300: the check;
- 2400: "Paid to Example Yard Co." and the date;
- 2250–2900: the glow fades;
- 3900: the panel closes to the paid state.

With reduced motion, it goes straight to the final state. The old rising glow above the panel is removed. The proposal no longer counts up again after payment.

**Checks:** real-time screen recording at 393×852; screenshots at 375×667; no console errors.
