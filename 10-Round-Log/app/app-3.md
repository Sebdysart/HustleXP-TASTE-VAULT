# App-3 — copy the references (2026-12-09)

**Founder input:** App-2 scored 6/10, "we still dont stand out still basic level app not enterprise polish level". Picked references: Apple Wallet / Apple order, Uber / Uber Eats tracking, Cash App / Revolut detail. Visuals: "Yes, photos and map".

**What changed (structure, not styling):**
- Request = Apple order tracking: large left title, 4-step horizontal tracker (Requested · Quotes · Booked · Done, current dot pulses), the customer's own photo as a full-width card, grouped inset rows, Share / Contact support / Delete request as grouped actions. No primary pill.
- Proposal = Cash App / Revolut detail: business monogram avatar with verified badge, huge amount ($132.12 counts up), first-job chip, three circle actions (Message · Decline · Help), fee breakdown with $9.00 struck to $0.00, proposal rows. Choose a date → white pay sheet (only white panel) → paid state (Message · Calendar · Help, green Paid chip).
- Task = Uber tracking: dark illustrative map top half with address pin and floating status chip, bottom sheet with title, 5-segment progress ("Step X of 5"), business row with message button, proof photo strip, agreed work / address / paid rows. Proof sheet → code → quiet-edge win + card → Job complete, Leave a review.
- One job carried through all three screens (Rake and bag the leaves) so the loop reads as one story.
- Type switch: Geist (new) vs Manrope (current).

**Assets:** proof1–3 are crops of `montage/rake-leaves-v1.mp4` frames with the generated person cropped out. Map, business, address and prices are illustrative.

**Checks:** driven at 393×852 and 375×667 through request, proposal (date, pay, paid), task (scheduled, proof, sheet, code, win, complete); no console errors. Fix: toast now clears when a sheet opens.

**Open:** founder score; Geist vs Manrope; win moment (quiet edge used here).
