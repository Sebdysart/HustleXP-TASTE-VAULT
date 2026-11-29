# Round N fix pass (Round Protocol step 7)

A critic reviewed round N. Read `/home/claude/north-star/critique-n/review.md` and every image in that folder; its mocks show the fixes.

**Build in place:** `/home/claude/north-star/work-full-n/` → `/home/claude/vault-new/09-Prototypes/north-star-v2/n/`. First keep a copy as `north-star-v2/n-pre/`.

**Keep Register** (`/home/claude/vault-new/00-Start/Keep-Register.md`) still binds. Only these sections are unlocked:
- Nextdoor;
- the hero demo card header;
- services titles and chips;
- the montage stills.

Both variants stay switchable, so the founder picks. Change the preview's **default** to Nextdoor B and header B. `build.py --no-compare` should bake in B/B for now; the founder's pick will override it.

## Fixes
1. **Icons: pixel pass.**
   - Snap strokes to the pixel grid at the sizes actually used (18, 20, 24, 32), so they're crisp on 1x screens. Use per-size tuned symbols if needed; this matters most for the reviewed check, which merges into its fill, and the source icon at 18px, which loses its lines.
   - Redraw "neighbors" as one object that follows the half-fill rule (one violet face, not a filled bubble). It must read at 32px.
   - Make "insured" read as cover, not power: the shield's own face takes the violet plane, with the bolt as a cut or line.
   - Regenerate `icons-sheet.png`.
2. **Nextdoor B.**
   - Merge Dennis's two posts into one card with two dated entries (19 Jun and 2 Jul), so there are two equal cards.
   - Don't add a "2 posts" label; the two dates say it.
   - Keep the promise row for now. Whether it moves to the trust section is a founder decision. Trim the row's height and spacing per the critic's mock.
   - Bring the phone height down as far as layout allows, aiming for about 1,000px or less.
3. **Header B: the status follows the demo.** It reads "Request · Draft" during the chat, "Request · Quoted" when the quote arrives, and "Request · Chosen" when "Quote chosen" lands. The resting state is "Chosen", not "Quoted" above "Quote chosen".
4. **Header A.** Change the title from "New request" to the customer-side label "Your request", because "New request" is the business-side label in the product. Keep the context line. Optionally, lighten the tinted band so it reads less like a branded widget; that's your call by eye.
5. **Services chips.** At two columns (360–768), "TV and fixture mounting" and "Describe your task" each span the full row, so neither wraps.
6. **Montage stills.**
   - Swap the rake still for a 1:1 crop of the fence clip's new boards (see `critique-n/shots/beat/fence-mock.webp`). The order is wash, paint, fence.
   - Run the authenticity check: no text, no house numbers, no logos.
   - Fix `sizes` so phones at 3x get a large enough source.
   - On phone, use a 16:9 swipe row with snap and a peek of the next tile instead of 114px portrait crops. The paint tile must show the roller, not just the wall.

Nothing else changes.

## Check and deliver
- **Regression:** run `regress.py compare n <index.html>` with B/B and with A/A against your own round N captures. Only the items above may differ. Locked sections must stay at 0% against round M.
- **Before** must still equal round M at 0%.
- **Hygiene:** every gate at 5 widths, for all four variant combinations.
- **Capture:** run `regress.py capture n2` with B/B.
- **Side-by-sides:** N-pre | N2 for each fix, saved in `work-full-n/side-n2/`.
- **Report:** keep it short, and list any new strings.

**Hard rules:** no git, no publishing, no spending. Write only in `work-full-n/`, `north-star-v2/n/`, `north-star-v2/n-pre/`, `tools/baseline/n2/`, and the compare tool's output folder.
