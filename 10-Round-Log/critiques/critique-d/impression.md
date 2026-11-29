# Impression review: north-star-v2 / d

## 1. Gut first (written after looking at the captures, before sheets or measuring)

**Gut score: 5.5 / 10 against the board.** Founder's 5.5 holds up.

Biggest gaps against the board:
1. **It doesn't look like a brand.** Airtasker has a heavy condensed display face, scribbled blue illustration over real photos, and one saturated brand blue. DoorDash has its red, a logo lockup and studio food photography. Ours has a stock lightning-bolt glyph, a wordmark set in the same Manrope as everything else, and near-black with one purple. You could rename the page and nothing would break.
2. **It keeps saying it isn't real.** "Example" chips, "Demo Plumbing Co.", "Demo Assembly Co.", "Demo Cleaning Co.", and "The business, prices and dates are made up" appear in the hero, trust, how-it-works, people, business and FAQ sections. The board never hedges. Every hedge tells a stranger "pre-launch".
3. **It's one flat dark tone all the way down.** The board alternates full-bleed color fields (Airtasker blue, DoorDash red and butter-yellow, Uber black) with light sections. Ours is dark grey cards on near-black for about 8,500 px, with one purple slab. It has no light section, no color change and no full-bleed image, so nothing gives a sense of pacing.

Missing (not "too loud"):
- Any proof of scale or reality: no count (Airtasker's "160,000 Taskers have earned on…"), no rating, no named real business, no review or testimonial (Flowform's "Voices"), no press, no app badges, no named guarantee.
- A people-first photo with real production quality. The board's photos are crisp, warm and lit. Ours look generated: soft faces, a smeared drill and tools in the "work in progress" shot, moody grey Pacific Northwest scenes.
- A single dominant hero image. Airtasker shows one person at full height with two chips. Ours stacks a purple slab, an inset photo, a chat panel and a request card, so no single layer wins.
- A brand illustration or graphic device that belongs to HustleXP, like Airtasker's blue scribble overlays or the Pinverst painted band. The footer night-lake scene is the only one, and it's at the very bottom.
- A light or bright surface anywhere above the footer.
- A real logo mark.

### Per-section gut scores (against each section's closest board shot)
| Section | Closest board shot | Gut |
|---|---|---|
| First screen / hero | airtasker-become-tasker, doordash-home-address-hero, uber-home-ride-form | 5.5 |
| Trust ("What you can count on") | airtasker-trust-safety | 6.0 |
| Services ("What can we help you with?") | uber-explore-service-cards / pin7 dark bento | 5.0 |
| How it works (bento) | flowform-studio-bento / pin7 | 5.0 |
| People ("Real jobs, done by local businesses") | doordash-dasher-safety-split / uber photo mosaic | 5.5 |
| Business (purple slab) | airtasker-become-tasker (color field + photo + cards) | 6.5 |
| FAQ | airtasker-trust-safety layout | 5.0 |
| Footer (night-lake scene) | pinverst-illustrated-footer-frame | 6.5 |
| Mobile 390 overall | n/a | 5.0 |

## 2. Captures
Everything is in `/home/claude/north-star/critique-d/impression-shots/`. Pages were served through Playwright request routing using `work-a/vault_route.py`.
- First screens at 0, 3, 6, 10 and 16 s: `first-1440-t*.png` (1440×900) and `first-390-t*.png` (390×844 at 2x).
- Full pages: `full-1440.png` (8,527 px tall) and `full-390.png` (12,462 CSS px tall).
- Per-section crops: `sec-1440-*.png` and `sec-390-*.png`. Mobile sections are also tiled side by side for viewing as `view-390-*.png`.
- Defect crops: `defect-390-chat-clip-t10.png` and `defect-1440-fold-caption.png`.
- The console showed no errors and no failed requests.

## 3. Side-by-side sheets (unlabeled 4-ups, every tile scaled to 1440 wide)
Files are `4up-<section>.png` at full resolution, plus `-preview.png` at half size. Tile order is shuffled. The key is in `4up-key.json`, read left to right, top to bottom:
- first: Uber, Airtasker, **ours**, DoorDash
- trust: AT-trust, **ours**, AT-tasker, DD-dasher
- services: Flowform, Pin7, **ours**, Uber-cards
- how: Pin7, **ours**, Flowform, AT-trust
- people: DD-dasher, Flowform, Uber, **ours**
- biz: AT-trust, **ours**, DD-dasher, AT-tasker
- faq: AT-trust, Flowform, **ours**, Uber-cards
- footer: Pinverst, Pin7, DoorDash, **ours**

**Would a stranger pick ours as the weakest first screen?** Probably yes, though not by much. Uber's shot is plainer but looks completely sure of itself: black, one form, a photo grid. Airtasker and DoorDash each look like an unmistakable brand. Ours is the only one that reads as a well-made startup template. It has four layers of UI over a purple slab, a lightning-bolt glyph, an "Example" chip, and a disclaimer caption cut off by the fold. Nothing on it is broken. It just doesn't claim anything. In the section sheets ours is never the most amateur tile. It is consistently the least branded and the most text-dense.

## 4. E1–E8 scoring: not done
Step 5 of the brief says to read the E1–E8 table in `01-Principles/North-Star-Mode.md`. The task also said not to read other vault notes, and the read was blocked by the permission system. I didn't work around it. This review is gut and board comparison only, with no E-scores.

## 5. Measurements (supporting the gut, taken afterward)
- About 76% of all page pixels are near-black (luminance below 40) at both widths. Light pixels (above 200) are 3% at 1440 and 5% at 390, and most of those are text. The board pages are mostly light or saturated color fields.
- The whole page uses one typeface: Manrope for the wordmark, display and body. Airtasker pairs a condensed heavy display face with a humanist body face, and DoorDash has custom heavy caps.
- The static HTML has about 25 visible hedge strings: "Example" ×8, "Demo … Co." ×9, "made up" ×4, plus lowercase "example" ×4. The scripts add more, including 12 "Demo X Co." references.
- The same quote card appears 4 times: hero $145.13, trust $96.75, how $96.75, FAQ $172.00. A step-progress bar appears 5 times. The "Describe your task" CTA appears 6 times.
- How-it-works is 1,911 px tall at 1440 and 3,757 px at 390, about 30% of the mobile page.

## 6. Section by section against the board

**First screen (1440, 5.5).** Closest shots: airtasker-become-tasker, doordash-home-address-hero, uber-home-ride-form.
- Good: the input-plus-button bar is DoorDash-grade, and the location line copies Uber's "Seattle, US" pattern.
- The right half has four stacked layers: a purple slab, an inset photo, a chat panel and a request/quote card. No single image dominates the way Airtasker's tasker does.
- The man's photo is soft and slightly generated-looking. He is looking down at a phone, so there is no eye contact and no warmth.
- The headline breaks "Your / to-do list, / handled." and leaves "Your" stranded on its own line.
- The caption "The chat beside the photo is an example…" is cut off by the fold at y≈870–900. By 16 s the quote card has grown to y≈895 and touches the fold.
- Missing: a logo with presence, brand color as a field rather than a slab, and any proof or number.

**First screen (390, 5.0).** Headline, input and chips fit well above the fold.
- The chips row is cut off at "Clean t…". It's a scroller, but it reads as overflow.
- At 10 s the chat body scrolls under the progress header, so a half-clipped title line shows (`defect-390-chat-clip-t10.png`).
- "Serving the Eastside" plus a four-sentence disclaimer paragraph sit under the panel.

**Trust, "What you can count on" (6.0).** Closest shot: airtasker-trust-safety. The structure is nearly identical: photo with floating chips on the left, headline and three icon rows on the right.
- What's missing compared with Airtasker is the light background, the brand illustration over the photo, a human portrait looking at the camera, and a "5.0 ★ Overall rating"-type proof chip.
- Ours has four chips on the photo against Airtasker's three. Each chip is denser, two of them say "Demo Assembly Co.", and the caption reads "Example updates…".
- On mobile the image and chips come before the headline, so the section opens on UI chrome.

**Services (5.0).** Closest shot: uber-explore-service-cards (and pin7).
- Uber's cards are compact, roughly 160 px tall, with a title, a one-line description and a product render.
- Ours are about 300 px tall, mostly empty, have no description, and repeat the same white "Get a quote" pill seven times.
- The 3D chibi characters clash with the realistic photography everywhere else. They all wear the same dark-purple uniform, so they blur together.
- The grey second line of the header, "Local businesses across the Eastside.", is a repeated device that weakens each header.

**How it works (5.0).** Closest shots: flowform-studio-bento and pin7.
- The board bentos are large type and large imagery with very few words per tile.
- Ours puts full app screens in tiles: job-detail tables, a fee breakdown, "Separately stated sales tax / Confirmed at checkout", and a "Behind the scenes" checklist.
- "Approve the quote" leaves a dead empty column under the "Behind the scenes" chip, about 380×380 px at 1440.
- The drill photo in "Work in progress" has visible smear artifacts around the bracket and tools, and at the bottom edge.
- It reads like product documentation, not marketing.

**People, "Real jobs, done by local businesses" (5.5).** Closest shots: doordash-dasher-safety-split and the Uber photo mosaic.
- The mosaic layout is right.
- The photos are grey, wet and desaturated, and look generated: pressure-washer woman, painter, truck. DoorDash's shot is saturated, lit, low-angle, and has a branded bag in frame.
- The headline promises "Real jobs", then every card carries an "Example" chip. That is a direct self-contradiction.

**Business, purple slab (6.5).** Closest shot: airtasker-become-tasker. This is the best section and the only one where brand color is used as a field.
- The business-owner photo is the most credible on the page.
- The opportunity card is too dense. It has 9 fields, and Airtasker's cards have 2–3.
- The "made up" disclaimer sits directly under the CTA.

**FAQ (5.0).** No direct board analogue, so compared with the airtasker-trust-safety split.
- The left column repeats the quote card for a fourth time ($172.00, "Demo Cleaning Co.") over another dim photo.
- The accordion itself is fine.

**Footer, night-lake scene (6.5).** Closest shot: pinverst-illustrated-footer-frame. It is a good translation of the board idea and the most "ownable" thing on the page.
- Pinverst's frame is a light card on a bright gradient, so the painted band pops. Ours is dark-on-dark, so the frame barely reads.
- The scene is the page's one brand moment, and it only appears at the very bottom.

## 7. The five-second question
What makes a stranger say "this is a real, premium company" in the first five seconds:
1. **A confident, ownable identity.** That means a real logo mark plus a signature type and color system used at full volume: Airtasker's condensed display face on a full blue field, DoorDash's logo lockup on red. **This page lacks it.** It has a generic bolt glyph, one typeface for everything, and the dark-mode-plus-purple look of a thousand AI startups.
2. **One dominant, high-production human photo.** It should be real, lit, warm and ideally looking at the camera, with at most 2–3 small proof chips (Airtasker $179 / "New job alert"). **Partly lacking.** The photo exists but is inset, crowded by two UI panels, and soft enough to read as generated.
3. **Evidence that it exists and is used, with zero hedging.** A number, a rating, a named guarantee or real partner businesses, stated without apology. **This page lacks it most.** It shows no proof at all, and the first screen alone says "Example", "Demo Plumbing Co." and "…is an example…" at the fold. The page actively tells strangers it isn't real.

What it does have is a clear promise and a working-looking input, the DoorDash and Uber move. That's why it isn't below 5.

## 8. Verdict
**5.5/10.** It's competent, consistent and honest, and it reads as a template-grade startup page. The gap to the board isn't polish. It's identity, light and color rhythm, photo quality, and confidence. A stranger would likely pick ours as the weakest first screen in the 4-up, so a score above 6 isn't justified.

## 9. Ranked changes (biggest score lift first)
1. **Stop disclaiming in the visible layer (all sections, both widths).**
   - Drop the "Example" chips from the photo cards in People and Trust.
   - Replace "Demo Plumbing/Assembly/Cleaning Co." with neutral role labels such as "Local plumber · Bellevue". Don't invent real-sounding company names.
   - Cut the hero fold caption (1440 y≈870) and the four-sentence mobile hero paragraph.
   - Keep one honest page-level note, for example a single line in the footer or a small "Illustrative" tag on the hero chat only.
   - Reference: no board shot hedges. airtasker-trust-safety shows "Job completed / Payment released" chips as plain fact.
2. **Simplify the hero to one dominant photo (1440, right half).**
   - Remove the purple slab-plus-inset framing, or let the photo fill the slab edge to edge.
   - Keep at most two small chips. Use the quote total ("$145 · reviewed by HustleXP") as a big-number card, plus one pill.
   - Move the full chat demo into How it works.
   - Reset the headline to two lines: "Your to-do list, / handled."
   - Use a sharper, warmer photo, ideally a person looking near the camera.
   - Reference: airtasker-become-tasker (one person, a $179 card and a "New job alert" pill).
3. **Introduce light and color rhythm.**
   - Turn the Trust section (1440 y 936–1932) into a light section with ink type, as in airtasker-trust-safety.
   - Rebuild People as a full-bleed split: photo bleeding off the left edge, a flat color field on the right with one headline and one short paragraph, as in doordash-dasher-safety-split.
   - Goal: get light and color surfaces from about 3% to over 25% of the page.
4. **Give the brand a face.**
   - Design a real logo mark to replace the bolt glyph.
   - Add a display face for H1 and H2, distinct from Manrope body text.
   - Carry one brand graphic device through the page. The night-lake illustration style or a scribble overlay like Airtasker's on the hero and trust photos would both work.
   - Reference: Airtasker's condensed display face and blue scribble overlays, and the DoorDash logo lockup.
5. **Add a proof strip of true facts directly under the hero.**
   - Example items: insured businesses only, every quote reviewed, pay after you approve, serving 5 Eastside cities.
   - Add real numbers or a rating only once they exist.
   - Reference: Airtasker's "160,000 Taskers have earned…" band (visible at the bottom of airtasker-become-tasker).
6. **Replace generated-looking photography,** prioritizing these three:
   - the drill "Work in progress" shot in How it works (smear artifacts)
   - the hero man
   - the grey People trio

   Reference: the color and light in doordash-dasher-safety-split.
7. **Cut How it works by about half (1440: 1,911 px down to about 1,000 px; 390: 3,757 px down to under 2,000 px).**
   - Three tiles, one large visual and one sentence each.
   - Drop the "Behind the scenes" chip, the payment-complete chip and the sales-tax rows.
   - Fill or close the empty column in "Approve the quote".
   - Reference: flowform-studio-bento.
8. **Tighten Services.**
   - Make cards about 180 px tall, with a title, a one-line description and the render.
   - Make the whole card clickable and remove the 7 repeated pills.
   - Choose either 3D renders or photography for the page, not both.
   - Reference: uber-explore-service-cards.
9. **De-duplicate artifacts.**
   - Keep the quote card twice at most (hero and How), and remove it from Trust and FAQ.
   - Keep one progress bar style, in How only.
   - Use the FAQ left column for a single human image or nothing.
10. **Mobile fixes.**
    - Put the Trust headline before its image.
    - Fix the chat-body clipping under the progress header (t≈10 s).
    - Let the chips row show a peek affordance or wrap, so it doesn't look cut off.
