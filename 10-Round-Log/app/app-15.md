# App-15: speckle canvas (2026-12-10)

**Founder:** shared a speckled black texture: "should we swap out the greyish black texture we've been using and use this". Claude's view was not as-is, but worth a toned-down test behind the glass. Founder: "yep do it".

**Reference measured:**
- cool blue-black, about #101216 (mean 18);
- heavy speckle (luminance std 8.1, max 119);
- a soft vertical light band.

Saved as `05-References/external/app-texture/speckle-black-founder.png`.

**Built ("Canvas texture" switch, Night only):**
- A seamless 384px speckle generated to match the reference's character, tinted to the mark's lavender-white.
- It runs at a third of the reference's strength: on the Night canvas the luminance std is 2.9, the mean 21.7 and the max 55.
- Fine grain plus rare bright specks (0.12%).
- The light band moved to the upper left as a soft violet glow, after the mark's light direction.
- **Placement:** the canvas and the map only, so the glass controls have something to frost.
- **Panels stay solid:** task sheet, sheets, the live card, the request summary and the pay panel.
- **Contrast:** secondary text (#ABA6B8) still clears 4.5:1 against the brightest speck.

**Why toned down:**
- At full strength this is App-9's grain about three times stronger, the look Martin called dated.
- Small grey text on noise hurts readability.
- The reference is blue-grey, not the chosen Night violet.

**Checks:** request, proposal, task (proof), and flat for comparison, at 393×852; no console errors.
