# App-10: glass pass (2026-12-10)

**Founder relaying Martin on App-9:** "gives off too old, doesnt feel futuristic, modern app". He asked for references, then: "yep build it".

**Diagnosis:** the App-9 bevelled tiles (top-lit gradient, drop shadow) and the film grain read as an older dark-UI style. The parts that already felt current were the morphing moments (pay, completion).

**References given:**
- Apple's Liquid Glass design gallery (developer.apple.com/design/new-design-gallery);
- Apple Maps and Find My for the task screen;
- Wallet / Apple Pay for proposal and pay.

**Principle:** the content layer carries the brand, and glass controls float over it.

**Built (Style switch, Night canvas: Glass vs App-9 texture):**
- **Flat Night content layer:** no tile bevels, no grain.
- **Floating glass controls:**
  - Back, More, the map chip, the message button and the sheet close buttons;
  - a translucent fill with a top-down sheen, a 0.5px rim, a specular top edge and a 22px backdrop blur.
- **One glass action bar** (Message | Decline / Calendar | Help) instead of three circles.
- **Scroll edges:** content softens and fades under the top navigation and the bottom button (progressive blur, iOS 26 style). The bottom button floats with its own shadow.
- **Sheets grow out of the control you pressed.** The pill or row clips open into the sheet, its colour cross-fades to the sheet's, and the content blurs in. This works for Choose a date, Continue → Pay, Review completion proof and Show my code.
- **Sheets are frosted** at 84% opacity so text stays readable. The pay panel stays white.

**Not done (layout kept):** no edge-to-edge hero changes.

**Open for Martin:** whether our Expo version can render native glass, or whether production fakes it with blur.

**Checks:** request, proposal, the date morph mid-frame, the pay morph mid-frame, task, proof sheet and a scrolled request at 393×852; no console errors.

**Founder review:** 7.5/10, "better" on modern/futuristic.
