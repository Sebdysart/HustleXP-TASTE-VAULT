# App-9: three blacks (2026-12-10)

**Founder:** shared two dark references ("3 differnt blacks here"), then said "yes build it" to the plan. References are in `05-References/external/app-texture/`.

**Sampled from the references:**
- **Canvas:** lit from the upper left, about #282A2F falling to #080A0F, with a faint lift at the bottom right.
- **Raised tiles:** #25–#31, lighter at the top, with a 1px top highlight and a soft shadow.
- **Wells:** darker than the tile (#17 on #24), holding the icon.

The order is well, then canvas, then tile: depth without colour.

**Built, tinted to the mark's violet (Texture switch, on Night only):**
- **Canvas:**
  - one upper-left light (#312C3E to #0C0A11) and a faint bottom-right lift;
  - film grain at 5% (overlay).
- **Tiles (things you press):** Back, More, the action buttons, the message button, the first-job chip, the avatar, the map chip, the grouped button list and the date options. Each tile has a top-lit gradient, a 1px top highlight and a soft drop shadow. Sheets and the task panel get the same top rim.
- **Wells (things that hold something):**
  - a dark circle inside each action button, holding the icon;
  - the tracker and progress tracks;
  - the completion code.
- **Not used:** the 3D clay icons (stock-render look, would fight the icon set).
- **Still applies:** the open receipt rows stay; the one white pill stays.

**Unlock:** Brand-from-the-Mark's "flat fills, no gradients" is lifted for the app, but only for one canvas light and tile rims, on the founder's go.

**Fixes:**
- The closed sheet's upward shadow was spilling over the bottom pill. This also affected App-7 Light. Shadows now show only when a sheet is open.
- Texture rules had overridden the lit tracker point; that is fixed.

**Checks:** request, proposal, date, task and code, textured and flat, at 393×852; no console errors.
