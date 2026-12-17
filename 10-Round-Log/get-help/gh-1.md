---
title: /get-help revamp, round gh-1
date: 2026-12-16
tags: [hustlexp, design, get-help]
status: active
---

# /get-help revamp: gh-1

**Ask (founder, 2026-12-16):** "now can we work on our https://www.hustlexp.app/get-help page needs a full revamp, find reference material to act on, ensure we make this the highest quality output yet"

## The live page today
Screenshots are in `05-References/get-help/live-2026-12-16-*.webp`, and the numbered sheet is `img/hustlexp-get-help-weakest-areas.png`. Its six weakest areas:
1. A generic headline that doesn't say what happens next.
2. A glowing composer with a sweeping edge, and the AI line sitting above the box.
3. About 300 px of dead canvas.
4. Nine thin rows for services.
5. An empty bottom.
6. A checkbox list where "Available to request" and "Activity availability" repeat on every row.

## Founder form (2026-12-16)
- **Fixes:** all six.
- **Headline:** keep "What can we help you with?".
- **Extras:** accepted the photo button, a short FAQ and service-area chips. Declined the live request card.
- **Fees:** both lines allowed (7.5% fee, first-job offer).

## References
- **v0 / Perplexity:** the composer as the hero.
- **Thumbtack:** how it works.
- **Apple Get Support:** category tiles.
- **Airbnb amenities / Filters:** a multi-select picker.

## Build
The source is in `11-Source/get-help/gh-1/` and the build in `09-Prototypes/get-help/gh-1/`. The page reuses the round P landing stylesheet, nav, trust icons, FAQ and footer.
- **Preview:** https://claude.ai/artifact/YachaYUDaKmtRaXRqTF5gY. A "Live today / Revamp" switch sits at the bottom; add `?poster` to hide it.
- **Hero:** the light composer, with Add photos (local preview), example chips that fill the box, and Send, which stays muted until there's text. Under it sit the AI privacy line, the first-job offer, "Nothing is booked until you approve it.", and the city chips.
- **How it works:** three steps, each with a fragment of the product. The fragments reuse the landing demo's illustrative gutter job. Then the three locked trust promises.
- **Services:** nine tiles with the 3D characters. The examples come from the live activities.
- **Picker:** tiles with a lit selected state, "Not offered yet" lines taken from the live data, and a bar with "Add N services". It returns to the composer with a removable tag, such as "Yard work: Lawn care, Tree service".
- **FAQ:** three of the landing's answers, verbatim.
- **Footer:** the landing's blended night footer, with "Prefer to text?" and "Text a photo" to (425) 366-7639.

## Critic (independent)
Applied:
- tightened the hero so How it works shows on the first screen at 1440×900;
- equal-height step fragments;
- lead copy no longer repeats the steps (it now uses the locked landing promise);
- lavender taken off decorative elements (tile arrows, step numbers);
- shine removed from the white footer button;
- a stronger selected state, and the bar lists names, not a count with a dot;
- dot separators dropped;
- a nav current-page underline;
- trust body raised to 16 px;
- a status line after Continue;
- `<h3>` taken out of the tile buttons;
- `scrollbar-gutter: stable`;
- `inert` on the background while the picker is open.

Left for the founder:
- the service order on phone;
- plumbing, electrical and auto (see below);
- the static sheen on chips;
- the critic's suggestions (in the form).

## Blind judge
43 crops, scored blind. Blinding held only partly, because the HustleXP mark is visible.
- **Before fixes:** gh-1 was −0.2 against the reference average on desktop and −0.5 on phone. The live page was about −2.6.
- **Largest gaps:** the picker (−1.0) and How it works on phone (−1.0).

Applied:
- a darker scrim;
- a 2px lit selected edge with an 18% fill;
- a full-height phone sheet;
- step fragments lifted above their cards, with more padding;
- quieter city chips;
- wider tile descriptions;
- the solid nav on scroll.

Declined:
- **Five-question FAQ:** the founder chose a short FAQ.
- **Equal figure heights:** they are already equal (282 px in a 320 canvas); the poses differ.

## Open questions for the founder
- **Plumbing, electrical and auto.** The live page lists them as available to request, but Onb-11's note (2026-12-09) said "not offered yet". gh-1 follows the live page. The "Fix a faucet" chip comes from the landing's locked chips.
- **Order on phone.** Services start about 2 screens down because How it works fills the band he asked to fill. Should services come first on phone?

## New strings (proposed)
- Lead now uses the approved landing promise.
- "Add photos"
- Example fills: "Clean the gutters on my two-story house" (Onb-2), "Mount a 65-inch TV above the fireplace" (Onb-2), "Fix a leaky kitchen faucet", "Deep clean my two-bedroom apartment before guests arrive"
- "Serving the Eastside" (label for the chips)
- "Find the help you need" and its subline (live, kept)
- "Pick everything you need. You can choose more than one."
- "Not offered yet:"
- "Nothing selected yet"
- "Add N services"
- "Tell us about the job: what, where and when"
- "<Group> added: <services>."
- "Prefer to text?"
- "Send a photo of the job to (425) 366-7639 and we’ll set up the request."
- "Text a photo"
- "Design preview: on the live page, this starts your request and the follow-up questions."

## Production
This is a prototype only. The live page is Martin's code. After sign-off, a handoff brief goes to him; no agent touches his repo.
