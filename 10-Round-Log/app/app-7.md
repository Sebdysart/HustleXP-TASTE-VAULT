# App-7: canvas and open lists (2026-12-10)

**Founder:** "what more can we enhance going on from here the layout seems good but the black on the screens and input and clear price input boxes need to be changed" (screenshot of the paid proposal).

**Read:**
- The layout is locked as is.
- Two things to change:
  - the pure-black canvas;
  - the filled grey boxes around facts and the price breakdown, which read as input fields.
- This touches the locked light rule ("screens are pure black") and "dark mode only". The founder's request unlocks the canvas colour for this round. Which canvas replaces black is interpretive, so it is built as a switch.

**Built (Canvas switch):**
- **Light (default):** the pay panel's white everywhere.
  - Canvas #FFFFFF, grey #F4F3F8 for soft fills.
  - Black primary pill, like the Pay button.
  - Violet #7B1AFB / #6D28D9 for lit states (lavender is too light on white).
  - Light lavender map with a violet pin.
  - The completion sheet is white with the violet edge light and a black disc, the same as paying.
- **Night:** a lifted violet-night #13111A with #1C1A25 sheets, not black.
- **App-6 black:** for comparison.

**On both new canvases:**
- Facts and prices are open receipt rows with hairline dividers and no boxes. Total sits under a 1.5px rule at 19px.
- Grouped buttons (Share, Contact support, Delete) keep a soft fill so they still read as buttons.

**Fix:** the blue focus ring on Back after a tap. Focus now shows only for keyboard, as a lavender ring.

**Checks:** request, proposal, date, pay, paid, task, code and complete on Light and Night at 393×852, no console errors.

**Founder review:** 7/10. Canvas: Night. Open rows: keep. Night is now the default in the preview.
