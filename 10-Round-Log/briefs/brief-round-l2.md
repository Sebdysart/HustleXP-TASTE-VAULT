# Round L, fix pass (Round Protocol step 7)

A critic and a blind judge reviewed your round L build. Read both:
- the critic: `/home/claude/north-star/critique-l/gaps.md` and its `side-*.webp` images;
- the judge: `/home/claude/north-star/judge-l/verdict.md` and `scores.tsv`.

The judge put round L level with round J against the references (gap −0.37, within noise). Geist fixed the Airtasker problem; the surfaces are now what holds the page back.

Make the fixes below. These are the points the critic and judge agree on, filtered through the Keep Register. Build in place: `work-full-l/` → `north-star-v2/l/`. Keep a copy of the current `l/` as `north-star-v2/l-pre/` first.

1. **Strip the repeated ornaments.** The judge's most-marked flaw reads as rendering artifacts:
   - Delete the corner wedges and facets everywhere except at most 2 deliberate uses: the primary button facet and one hero-card facet.
   - Delete the floating violet underlines in card headers (`.panel-head`, `.nd-cap` `::after` and similar).
   - Unify radii to 12 and 16, plus pill. The locked FAQ and footer keep their own.
2. **Surfaces: match the product dashboard.**
   - Bring cards down to the dashboard's lightness (the critic measured ours 6–10 L* lighter: service tile, hero card, request card). Hold the services tiles until the brighter character renders arrive, so the current figures don't vanish.
   - The tonal shading must vary per surface as it does in the product (`ProductSurfaces.module.css`), not one 155° gradient on everything. Where in doubt, use a flat fill with a 1px top highlight. Depth comes from contrast between nested levels: well darker than body, body darker than cap.
3. **Hero.**
   - **One material:** the demo card keeps the same material through chat and quote states (no L* 3.4 → 15.9 jump).
   - **Chat bubbles:** match the product's, near-black (#06050A-ish) with a thin violet edge, as in `research-l/dash/` and `05-References/product-states/ps-customer-intake-conversation-*`.
   - **Loops without ghosting:** longest loop the source allows (5–6s clips), crossfade 0.15–0.25s at the best-matching window, or a hard cut if a frame pair matches within tolerance. Check all four clips, the gutter one included, and save before/after frames of each seam.
   - **"Example" label:** show it once, not three times.
   - **Phone:** equal 16px gutters, the card overlapping only the photo's bottom 96px, and the photo capped at about 240px.
4. **Nextdoor.** Take the quote out of the card and set it on the page under one thin rule, the Mercury way:
   - Julie's line large in Geist, with the byline beneath.
   - Dennis's two lines as a quiet secondary row.
   - "29 recommendations on Nextdoor" stays as the proof line, at about 32px.
   - No logo, avatars-in-bubbles or tags; that's the founder's "gimmicky" note.
5. **How it works.**
   - Fix the inverted nesting: flat step tiles, with the UI cards clearly lighter, a 24px-blur shadow and the dashboard chrome.
   - Top-align step 2's quote card (about 70px empty above it).
   - Fill step 3's empty left column with its checklist.
   - Replace the 64px numerals with small "01 / 02 / 03" labels beside the 2px stage bar.
6. **Section headings:** 64px → 52px at 1440, scaling down proportionally. Mercury, Stripe and Linear measure 31–48px.
7. **People montage.**
   - Remove the 10px bezel: the video fills a single 1px-hairline frame.
   - On phone, centre the subject with `object-position`.
   - No captions that name a job or town on generated people.
   - No visible pause button; it's locked off. The focus-only control stays.
8. **Business.**
   - Replace the flat #7B1AFB full-section field with the sign-in page's dark indigo field (see `research-l/live/signin-1440.png`). Violet stays as the accent and on the primary button.
   - The primary button must stand out clearly from the field again: K.1 managed 6.2:1 and L is down to 1.6:1, a regression. Aim for at least 4.5:1, using the faceted violet or a white pill.
   - On phone, cap the photo at about 200px.
9. **Services.**
   - The figures fill their tiles: raise the figure size or cut the row height.
   - Make each tile one whole-tile link with a 20px arrow, keeping "Get a quote" as its accessible name.
   - Drop the `.svc-foot` hairline.
   - Make the "More services" chips equal width.
10. **Footer link bug:** the footer "Sign in" points to `/signin`. Point it to `/sign-in`. Change the href only, nothing visual.

**Do not do** these judge suggestions; they conflict with locked founder decisions:
- a visible pause control;
- a Nextdoor logo or source mark;
- job or town captions on generated footage.

## Check and deliver, as before
- Lay each section out side by side as L-pre | L | best reference.
- Run `regress.py compare l <index.html>` against your round L baseline. FAQ and footer should be unchanged apart from the href. Then recapture `regress.py capture l2 <index.html>`.
- Run the full hygiene gates at the 5 widths.
- Report concisely: each fix done or changed, with the reason, and the weakest section left.

Hard rules: no git, no publishing, no spending. Write only in `work-full-l/`, `north-star-v2/l/`, `north-star-v2/l-pre/` and `tools/baseline/l2/`.
