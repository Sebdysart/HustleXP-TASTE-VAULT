# Round O fix pass (Round Protocol step 7)

**Read:** `/home/claude/north-star/critique-o/review.md` and its images, including the two mocks.
**Build in place:** `/home/claude/north-star/work-full-o/` → `/home/claude/vault-new/09-Prototypes/north-star-v2/o/`. Keep a copy as `north-star-v2/o-pre/` first. Also rebuild `work-full-o/prod/`.
**Binding:** the Keep Register.

Fix only these defects in round O's own changes:

1. **Status and stepper agree at every moment.** No 3s window where the stepper says Done and the status says Scheduled, in autoplay, on click or on chip switch. They switch on the same frame.
2. **Stage transitions overlap; no blank card.**
   - The outgoing stage fades or slides out while the incoming stage comes in, as a crossfade or overlap with Motion at bounce 0, about 240–320ms total. Remove the 440ms dead delay.
   - Elements shared by both stages (the business row, the request row) stay put and don't fade out and back in.
   - Under reduced motion it's an instant swap.
3. **Truncation at 360 and 375.** Apply the critic's mocked fix: request title at 14px and 8px side padding below 400px, or your better equivalent. All four job titles must fit with no "…" from 360 up. Space the stepper steps evenly at 360 (no 8px squeeze).
4. **Footer regression.** Restore round N's footer link exactly: label "How it works", the href `#business`, in the Businesses column, pixel-identical to round N's footer. The brief's premise was wrong: that link never pointed to the removed section. The footer must then match round N at 0%.
5. **Merged proof row, one type step up on desktop**, per the critic's mock `side-merged-mock-1440.png`:
   - "29" as a Geist 32 figure, still a link to `NEXTDOOR_URL`, with "recommendations on Nextdoor";
   - Julie's quote on two lines, with her name below.

   Phone adapts proportionally. B-refined stays untouched on the switch.

Nothing else changes. Don't drop the status line; that's a founder decision for the next form.

## Check and deliver
- **Regression:** `regress.py compare o` (your round O baseline). Only the demo card, the merged row and the footer link may differ, and the footer must equal round N.
- **Before:** must still equal round N at 0%.
- **Hygiene:** all gates at 5 widths for both variants, including contrast at every stage and job at 360/390/1440, and the filmstrip check that no frame is blank during a stage change.
- **Capture:** `regress.py capture o2`.
- **Production build:** it matches the default.
- **Side-by-sides:** O-pre | O2 in `work-full-o/side-o2/`.
- **Report:** keep it short.

**Hard rules:** no git, no publishing, no spending. Write only in `work-full-o/`, `north-star-v2/o/`, `north-star-v2/o-pre/`, `tools/baseline/o2/` and the compare tool's output folder.
