# Red team: why our process failed (scored 22/22, the founder says 4/10)

Lens: the process, not the page. I read the Quality Scorecard and its anchors, DESIGN.md, Brand-from-the-Mark, Taste-Principles, AI-Slop-Tells, Motion, Type, Shape-and-Depth, the Landing Kit, Landing-Page, Reference-Board, Landing-References, brief-r0, brief-r1, review-r0..r3 (briefs) and Round-0..3-Review. I put r3 next to the reference board at full resolution and measured both.

Captures and measurements (outside the vault): `/home/claude/north-star/redteam/process-work/`
- `r3-1440-0..3.jpg`: r3 at 1440, in four slices
- `ref-*.jpg`: the ten reference-board images, downscaled
- `cmp-hero.jpg`, `cmp-sec.jpg`: the round 3 reviewer's own comparison sheets
- `air-hero.jpg`, `air-how.jpg`: Airtasker hero and how-it-works

## Verdict in one paragraph
The pipeline worked exactly as designed. The design was wrong. All eleven checks measure how few flaws the page has, and none measures how good it is. Every rule that touched expression came from a slop-removal contract written to clean up an existing site (`DESIGN.md:5`, `mode: upgrade ... it is not a redesign`). That contract was then used to make a new landing page. Sebastian's bar is the reference board (`05-References/external/`). **No brief and no review in four rounds cites it once** (grep of brief-r0, brief-r1, review-r0..r3 and Round-0..3-Review: 0 hits for "Reference Board" or `external/`). The reviewers compared each section against the calmest sections of Uber, Ramp, Linear and Moov. They asked only subtractive questions ("anything slightly too loud"). They graded rule compliance with forensic precision: the 98th-percentile background pixel, a seam of 0–2 levels. A page with **0.14% violet pixels, 1.1% saturated pixels (Airtasker's become-tasker hero has 72%, DoorDash's address hero 77%), 82% near-black, zero shadows, a 64px maximum type size and 33 of its ~55 font-size declarations at 1rem or smaller** therefore came out "10.0". Nothing in the scorecard could subtract a point for being sparse, flat, small, static or forgettable.

---

## 1. Checks that reward hygiene instead of excellence

### Ten of the eleven checks measure absence, and the eleventh measures in one direction only
| # | Check | What earns a 2 | Kind |
|---|---|---|---|
| 1 | Reference test | "nothing looks **cheaper, busier or more templated**" (`Quality-Scorecard.md:13`) | One-directional. "Emptier", "smaller", "flatter" and "less ambitious" can't lose points. |
| 2 | Hierarchy | one thing leads when squinting | Absence of competition. A blank page with one headline scores 2. |
| 3 | Violet discipline | violet only on one button, links and focus | Absence of colour |
| 4 | System fidelity | values on the scale | Absence of deviation |
| 5 | No tells | scanner P0 = 0 | Absence of tells |
| 6 | Truthful copy | no unbacked claim | Absence of lies (necessary, but a floor) |
| 7 | Real imagery | approved assets, no artifacts | Absence of bad images. It never asks whether the images are good or enough. |
| 8 | Product as illustration | "built in code", "real component" | Provenance, not depth. A 3-field card counts the same as a full demo. |
| 9 | Accessibility | ratios, targets, reduced motion | Floor |
| 10 | Mobile first screen | the parts are visible, no dead band | Floor |
| 11 | Motion | "only feedback ... nothing loops" | Absence of motion |

Ship bar: 19/22, with no 0 on checks 1, 6, 7 or 9 (`:9`). A page earns 18 of 22 points just by not doing anything wrong. It can score **1 on the reference test ("mostly") and still get 21/22 = 9.5**.

### The anchors define Sebastian's bar as a 0
The reference Sebastian named ("Airtasker-style heroes with product UI") is the scorecard's worked example of **failure on four checks**:
- **Check 1, 0:** "A hero built like `ref-hero-airtasker-1440` (giant illustrated type, sparkles, a counts row) next to Uber" (`:74`).
- **Check 3, 0:** "`ref-hero-airtasker-1440` has two solid blue 'Post' buttons" (`:84`).
- **Check 7, 0:** "`ref-hero-airtasker-1440` on our page" (`:104`).
- **Check 8, 0:** "`ref-hero-airtasker-1440`" (`:109`).

The 2-anchors are Uber's hero ("one headline, one input, one solid button ... nothing else", `:72`) and **Ramp's FAQ, cited as the 2 for checks 2, 4, 5 and 6** (`:77, 87, 92, 97`). The FAQ is the most inert section of any landing page. It became the exemplar of a perfect score.

### Other scoring mechanics that inflate
- **"Checks that don't apply to a component score 2 when nothing in it breaks the rule"** (`Landing-Kit.md:254`). A button scored 22/22, "10.0" (`:258`). Absence became full marks.
- **"If two scores are both defensible, take the lower one"** (`:129`). This is strictness, but only along the hygiene axis. Nothing tells a reviewer to take the lower score when the page is plain.
- **The only checks that could have caught it were deferred or never run.** Gate B (blind "looks AI-made?") and Gate C (blind ranking) are "planned for round 3" (`:41`), and Round-3-Review says they "haven't been run". Even Gate C asks only "which company would you **trust** most" and mixes our page with the quiet `Landing References`. It never asks "which is most impressive" and never uses the board.
- **Gate A (logo swap) was passed while it was failing.** The r3 reviewer wrote: "A screenshot carries only the 1px lavender edge and the violet button" (`Round-3-Review.md:158`). The finished first screen "is still a well-made home-services site". It was marked "passes". The brand had nearly gone, and the gate still let it through.

### What's missing entirely
- **Ambition.** No check asks whether the page is the best version of what it could be.
- **Visual richness and layering.** Planes of depth, overlap, floating UI over photos, colour fields. r3 has one plane per section: a flat card on a flat canvas.
- **Product demo depth.** The product is an AI that holds a conversation. r3 types one sentence into a placeholder, then shows a card with three fields. Check 8 gave it a 2 because the card is "the v3 request card".
- **Craft parity with the board.** Detail density inside the product UI: Airtasker's "Payment received / Paint chairs / 2h ago / $179" chips over the photo. We have none.
- **Brand presence.** Brand recognition from a thumbnail. The board's brands own 70%+ of the pixels with their colour.
- **Emotional pull.** People at scale, a moment, warmth, delight.
- **Typographic scale.** The board's display type is 2–3× ours.
- **Composition variety.** In r3 every section is "heading top-left, then equal dark cards on #07060B".
- **A founder calibration check.** The scorecard was "calibrated" (`Landing-Page.md:82`) by scoring the old site at 2.7. It was never calibrated against anything Sebastian scored high.

---

## 2. Rules that over-corrected and drained expression

Each item gives the precise line, why it failed, and a rewrite that allows board-level richness and still bans real slop. The real tells are: gradient-as-content, glow-as-depth, ambient decoration loops, tracked-caps eyebrows, accented headline words, arrows welded to CTAs, sparkle icons, invented trust, and generated-looking people.

### 2.1 Violet only on one button
- **Lines:**
  - `DESIGN.md:13` (`signal: ... the ONE primary action`)
  - `Taste-Principles.md:13-16` ("Violet has one job")
  - `Brand-from-the-Mark.md:34` (rule 2)
  - `Quality-Scorecard.md:15` ("at most one violet button per screen. Count violet text, fills, borders, glows and icons")
  - `Color.md:40`
- **Root:** this was a mistranslation. `Reference-Board.md:11` reads "DoorDash red, Airtasker blue: flat fills ... For us: flat `#7C3AED` for the one primary action." The board's lesson was that one brand colour is used **boldly and flat, as whole fields**. The rule turned that into one colour on one button. Measured result: violet covers 0.14% of r3.
- **Rewrite:** "Violet is our field colour and our action colour. Allowed:
  - large flat violet fields (full bands, a hero panel, a colour block behind a phone or product card, Airtasker's blue block);
  - violet in illustration and in product-mock chrome;
  - violet-graded photography.

  On any one screen, exactly one *solid violet button* is the primary action. Other actions on a violet field are white or outline. Banned:
  - violet-to-indigo gradients as fills;
  - violet glow shadows;
  - violet text under 4.5:1;
  - violet as a decorative 1px border on resting cards;
  - the accented headline word."
- **Score it:** brand presence (new E5) rewards area and ownership. It doesn't count instances.

### 2.2 Flat everything, no shadows, no layering
- **Lines:**
  - `Taste-Principles.md:18-20` ("Depth comes from one surface step plus a border, not shadows")
  - `Shape-and-Depth.md:21-22` ("A soft shadow only on floating things ... Until then, the border and the surface step carry the depth")
  - `Brand-from-the-Mark.md:35` ("never by glows or gradients")
- **Effect:** board principle 4, "**Floating cards** show real product states" (`Reference-Board.md:14`), cannot be built. There is no dark elevation token, so nothing can float. r3 has 0 `box-shadow` declarations.
- **Rewrite:** "Layering is expected. Product cards, status chips and notification toasts may float over photos and break a frame's edge. Use the dark elevation token `--hx-elev-float: 0 24px 64px rgba(0,0,0,.55), 0 2px 8px rgba(0,0,0,.4)` plus the 1px border. Use at most two floating layers per composition, and every floating element must be a real product state. Banned:
  - coloured glow shadows;
  - a uniform soft shadow on every card (K2);
  - glass blur as a text surface;
  - orbs, blobs and auroras behind content."

### 2.3 No gradients, no glows, no light
- **Lines:**
  - `brief-r0.md:39` ("Background: flat `#07060B` canvas ... don't add shaders, gradients, glows, beams or textures")
  - `Brand-from-the-Mark.md:50` ("Gradient fills from the mark's colours")
  - `DESIGN.md:36, 39`

  Note that `DESIGN.md:30` says page backgrounds are Martin's call. The brief imposed flat anyway, which is stricter than the contract.
- **Board conflict:** `pin7-webflow-agency-dark-bento` is a dark card grid in which every card holds real UI lit by violet light. The board annotated it "Leave: glow-only cards" and kept only "hairline borders".
- **Rewrite:** "Banned: gradients on buttons, on text, and as the *only* content of a card or section (gradient-as-decoration, C1). Allowed:
  - photographic light: scrims, falloff, the night sky, a vignette that improves contrast;
  - one directional light source per section, upper left, that lights a real product UI or photo (pin7's treatment);
  - violet-tinted shadows *inside* photos and 3D renders.

  Test: delete the light. If the section loses nothing but mood, it was decoration. If the product UI loses its stage, it was lighting."

### 2.4 Small type and a capped headline
- **Lines:**
  - `Type.md:10` (`hero` clamp max 4rem = 64px)
  - `Type.md:20` ("3–7 words")
  - `Taste-Principles.md:23` ("Loud headline, quiet everything else")
  - section headings capped at 48px (`Type.md:17`)
- **Effect:** r3's largest text is 64px. Most text is 13–16px, which reads as UI chrome, not marketing.
- **Rewrite:** "Add `display` 96–128px (1440) / 48–56px (390), Manrope 800, −0.05em, for at most two moments per page (the hero and one section opener). Section headings go up to 64px. Body text on marketing sections is at least 18px at 1440. Keep: sentence case, one colour per headline, no accented word, no tracked caps."

### 2.5 Motion: one moment, played once, no demo loop
- **Lines:**
  - `Motion.md:17` ("Nothing else loops: not a photo rotation, not a typing demo")
  - `Motion.md:22` ("One hero moment per page at most ... Home, the night-sky loop")
  - `brief-r0.md:42` ("Your hero moment may play **once**")
  - `brief-r0.md:35` ("small inline JS only")
  - `Landing-Page.md:52`
- **Effect:** a live AI intake demo, which is what Sebastian asked for, is illegal under these rules. The "strike" was squeezed into a 2.5s one-shot.
- **Rewrite:** "A product demo may run a scripted, multi-turn sequence: message, AI follow-up question, answer chips, request card assembling, quote arriving. It starts when in view and pauses offscreen, on hover and on focus. It has a visible Pause/Replay control (WCAG 2.2.2) and can loop at most 3 times, then holds. The visitor can type to take over. Under reduced motion it becomes a static storyboard of all states. Banned:
  - ambient decoration loops (drift, kenburns, shimmer, pulsing dots, border beams);
  - bounce and overshoot easing;
  - scroll-jacking;
  - reveal-on-scroll on every section."

### 2.6 Whitespace and quiet as the default
- **Lines:**
  - `Taste-Principles.md:42-44` ("Organized, not decorated ... Whitespace does the work")
  - `Landing-Page.md:29` ("Two loud beats never sit next to each other")
  - `Landing-Page.md:33` (hero density "Low")
  - the rhythm map gives 6 of 8 sections a "Quiet" or "Medium" beat
  - `Landing-Kit.md:76` (trust strip: "no icons, numbers, card fill or violet ... fine print set large")
- **Rewrite:** "Every section carries one rich object: a photo with floating product UI, an interactive demo, a bento of real UI, or a full-bleed people shot. Text-only sections are allowed only for the FAQ and legal. 'Quiet' means fewer *competing* elements. It never means fewer *elements of substance*. Trust is shown with product UI (an insurance badge on a business card, an 'Ops reviewed' stamp on a quote), not set as fine print."

### 2.7 References read for structure, not look
- **Lines:**
  - `Reference-Board.md:8` ("Read these for **restraint and structure**, not for colours or layouts to copy")
  - `Landing-References.md:8` ("**for structure, spacing and behaviour, not for look**")
  - The Leave columns strip each reference of exactly what makes it good. Airtasker hero: "Leave: Giant illustrated display type, mascot, framed blue card" (`:27`). Airtasker how-it-works: "Leave: Phone frames on saturated blue blocks" (`:57`).
- **Effect:** Sebastian judged the *look*. The pipeline was told to ignore the look.
- **Rewrite:** "References set the **level of craft, richness and composition** we must match. Translate their colour into ours (blue field becomes violet field) and their claims into ours (counts become product demonstrations). Never subtract their richness. Leave only the specific slop tells and the claims we can't back."

### 2.8 Upgrade-in-place used to design a new page
- **Lines:**
  - `DESIGN.md:5` (`mode: upgrade ... it is not a redesign`)
  - `DESIGN.md:23` ("the page should look like the same HustleXP, designed by a careful person")
  - `Taste-Principles.md:11` ("The work is removing the tells, not a redesign")
- **Effect:** "Careful" is a hygiene word, and the whole contract is a Remove table. The north-star landing page *is* a redesign, but it ran under a removal contract.
- **Rewrite:** add a `mode: north-star` section. "The landing page is a new composition. The identity (dark, violet, Manrope, bolt, 3D characters, composer) is kept. The Remove table applies to tells only. One-line test: next to Airtasker and DoorDash at full size, ours is the one people remember."

### 2.9 Rejected directions that closed board patterns
- **Line:** `Taste-Principles.md:70` ("A white pill composer on a flat violet field (DoorDash) ... superseded by v3")
- **The conflict:** `Brand-from-the-Mark.md:49` bans "43°/62° diagonals", while the board's DoorDash Dasher split ("hard diagonal edge", `Reference-Board.md`) is listed as "What to steal".
- **Rewrite:** "A flat violet field behind the hero composer or behind product UI is allowed. A single straight split edge between photo and colour field is allowed. The bolt's own 43°/62° angles stay reserved for the mark."

### Rules that are right and must stay
These rules ban real tells, and nothing in r3's blandness traces to them:
- no tracked-caps eyebrows;
- no accented headline word;
- no arrow welded to a CTA;
- no sparkle or Zap icons;
- no invented numbers or ratings;
- generated people never named or quoted;
- WCAG on rendered pixels;
- lavender means lit.

---

## 3. Brief and workflow flaws

1. **The reviewers compared against the wrong references.**
   - The round 0 reading list (`brief-r0.md`, item 8) and all four review briefs point to `Landing-References.md` only. The board, which is Sebastian's bar, never appears.
   - The reviewers then picked the two *calmest* references per section: Uber and Thumbtack for the hero, Ramp and Mercury for how it works, Linear and Moov for the footer. The r2 reviewer's praise shows the logic: "it's as quiet as Linear and Ramp, and nothing is louder than its reference" (`Round-2-Review.md:85`).
   - `cmp-sec.jpg` shows the sheets: r3 sits beside Ramp's FAQ and Linear's footer, never beside Airtasker's floating-card hero or pin7's lit bento.
   - The sheets are thumbnails, at about 300px per page. At that scale every clean dark page looks finished.
2. **The kit froze the ceiling before design started.**
   - The Landing Kit was built, and self-scored 9.1–10, *before* the north star. `brief-r0.md:16` then said "**Reuse them** (copy markup and CSS) rather than redesigning them."
   - Result, in the r0 reviewer's words: "The three pages share the same kit below the hero, so they tie on most checks and differ mainly in the hero" (`Round-0-Review.md:11`). Six of the eight sections were decided before any designer opened a file, and the three "divergent" explorations only diverged in the hero.
   - A kit should be *extracted from* an approved north star, not used to fix one in advance.
3. **The kit components were judged in isolation.** A component can be perfect on its own and the page they make can still be dull. The scorecard had no page-level checks for composition or variety.
4. **Every round's brief only asked for subtractions.**
   - `brief-r1.md:22` ("Make it a 10") lists "optical alignment ... nothing slightly too big or too loud ... the same corner radius family".
   - Review briefs r1–r3, item 3, say "anything slightly too loud, repeated messages, small text".
   - Not one brief asks "what is missing?", "what would make this as rich as Airtasker?" or "is the product demo convincing?".
5. **The review briefs anchored the reviewers.** "The designer self-scored 22/22 again; rounds 1 and 2 were each reviewed at 9.1 (20/22); your job is to find what still stands between this page and a true 10" (`review-r3.md:3`). That frames the page as nearly done and the reviewer as a proofreader.
6. **Reviewers graded rules, not impressions.**
   - Each review is about 4,000 words of measurements: contrast at the 98th-percentile pixel, seams at 0–2 levels, 1440×790 fits, apostrophes.
   - No review records a gut reaction to the whole page before the measuring starts. The precision displaced the judgement and made the score look more credible than it was.
   - All three reviews put most of their attention on copy repetition and pixel polish.
7. **The reviewer was not independent.** The same model family read the same vault, rules and scorecard as the designer. "Independent" meant only "did not build it". The blind spots were shared by construction.
8. **No founder checkpoint on the visuals between r0 and the "final".**
   - Sebastian chose a combination in r0, from a reviewer's recommendation, and later made copy decisions.
   - The pipeline then ran three rounds on its own score and declared approval ("Must fix before approval: None").
   - His 4/10 arrived only at the end. A single "rate it 0–10 next to the board" after r1 would have saved two rounds.
9. **Honesty constraints removed richness and nothing replaced it.**
   - `Landing-References.md` ("Proof by demonstration, not by numbers") correctly drops the counts and ratings.
   - The intended substitute, a demonstration, was then capped: one-shot motion, inert product crops, a 3-field card, "small inline JS only".
   - Each claim we can't make needed a demonstration of the same visual weight in its place. The process deleted claims and never made the replacement a requirement.
10. **The product demo was never specified as a deliverable.**
    - The product has a V4 conversational intake with follow-up questions (`wt-states/src/features/get-help/conversation/v4/V4ConversationIntake.tsx`, `src/features/demo/DemoIntake.tsx`).
    - Landing-Page's candidate A, "The strike", reduced it to a request card filling in once.
    - No brief asked for a conversation, a follow-up question, answer chips, or the AI asking anything at all.
11. **The rhythm map designed the page as mostly quiet.** It mandates "quiet" beats and "Low" hero density, and was written before any visual exploration. A spreadsheet decided the page's energy level.

---

## 4. A redesigned scorecard

**Principle:** hygiene is a gate, not points. Excellence is the score. The founder and blind comparisons outrank the rubric.

### Part A: Hygiene gates (pass/fail, 0 points)
These must all pass to ship, and passing earns nothing:
- truthful copy (old #6);
- approved imagery with no artifacts (#7);
- WCAG AA on rendered pixels, focus, 44px targets, reduced motion (#9);
- the action on the phone's first screen (#10);
- scanner P0 = 0 with no tells from the *revised* tell list (#5);
- token fidelity (#4, now pass/fail with up to 3 deviations allowed when listed);
- one solid violet *button* per screen (#3, narrowed to buttons only).

A hygiene fix may never lower an excellence score. If it does, the fix must restore equivalent richness.

### Part B: Excellence (8 checks, 0/1/2 each, /16, scaled to /10)
Score every check from **full-resolution** side-by-sides at 1440 and 390 against the named board shots in `05-References/external/`. Thumbnails are not allowed.

| # | Check | 0 | 1 | 2 |
|---|---|---|---|---|
| E1 | **Board parity, side by side** | A viewer instantly picks ours as the weaker or "template" one (r3 next to `airtasker-become-tasker`) | Same league as the board in some sections and visibly thinner in others | Mixed unlabeled with `airtasker-become-tasker`, `doordash-home-address-hero` and `uber-home-ride-form`, ours isn't picked as weakest |
| E2 | **Hero impact (product + people + brand in one composition)** | Photo in a frame, text column, one small card (r3 hero, `r3-1440-0.jpg`) | Photo and product UI both present but side by side, not composed, and the UI is under 25% of the hero (Uber ride form's collage beside a form) | Person photo with 2–3 real product states floating over it, a brand colour field, the action dominant (`airtasker-become-tasker`, `airtasker-trust-safety`) |
| E3 | **Product demo depth (the AI intake)** | Static crops, or one sentence typed into a placeholder that leads to a card (r3 strike; r3 how-it-works crops are `inert`) | Scripted multi-turn conversation (message, follow-up, answer, card) but small, or only below the fold | At first-screen scale: the AI asks a real follow-up, chips answer it, the card assembles, a quote arrives; the visitor can type to take over; replayable. Matches Airtasker's how-it-works phone screens in size and fidelity (`air-how.jpg`) |
| E4 | **Visual richness and layering** | One plane per section: flat card on flat canvas, no overlap, no elevation (r3 everywhere) | Layering in the hero only | At least 4 sections with 2+ overlapping planes (photo, floating UI, chip, colour field, light), as in `pin7-webflow-agency-dark-bento` and `flowform-studio-bento` |
| E5 | **Brand presence** | At a 200px thumbnail the brand shows as one button and a 1px edge; the logo swap reads as "a generic home-services site" (Round-3-Review Gate A text) | Violet owns one section | You know whose page it is from a 200px thumbnail with the logo blurred: violet owns at least 15% of the first two screens as fields, light or graded photography (DoorDash red, Airtasker blue) |
| E6 | **Composition variety** | Every section is "heading top-left plus equal dark cards" (r3: services, how it works, for businesses, footer) | 2–3 distinct compositions | At least 5 distinct compositions: split photo/field (`doordash-dasher-safety-split`), bento of real UI (pin7), full-bleed people band, product-led hero, framed footer scene (Pinverst) |
| E7 | **Emotional pull and people** | One cropped photo and a montage at thumbnail scale with no moment (r3 cleaner, fence montage) | People at scale in one place | People at scale in 3+ places, each in a real moment with the product beside them (`doordash-dasher-safety-split`, `airtasker-become-tasker`) |
| E8 | **Type scale and voice** | Max 64px; most text 13–16px; headlines read as UI titles (r3) | One display moment | A display role at 96px or more on 1–2 moments, section heads up to 64px, 18px marketing body; the headline is memorable without the visuals |

**Hard caps (applied after scoring):**
1. **Parity cap:** the page can't score above **6/10** unless a blind side-by-side with the board is judged equal. Our page goes unlabeled, at the same width and full resolution, mixed with three board shots. Sebastian plus 4 people (or Sebastian alone for an interim round) pick the weakest, and ours must not be picked by a majority.
2. **Demo cap:** no score above **5/10** unless E3 is 2.
3. **Founder cap:** when Sebastian scores a round, the record shows his number. If the rubric differs from it by more than 1.5 points, the rubric is wrong. Recalibrate the anchors before the next round, and don't argue the number.

**Ship bar:** 8/10 on Part B, all Part A gates pass, the parity cap lifted, and Sebastian at 8 or more.

**Calibration check:** r3 on this scorecard scores E1 0, E2 0, E3 0, E4 0, E5 0, E6 0, E7 1, E8 0 = 1/16, or about 0.6/10. The demo cap and parity cap apply. That is harsher than Sebastian's 4, which credits "the vibe" (palette, crispness, honesty). So the new rubric errs on the strict side, which is the right direction after this failure. To bring it into line, add 1–2 anchor shots that Sebastian rates around 4 and set the 1 level on each check from them.

---

## 5. A revised workflow for the next attempt

1. **Calibrate first (about 30 minutes of Sebastian's time).**
   - Show 8 full-resolution images unlabeled: r3, four board shots, and three of the quiet Landing References.
   - He scores each 0–10 and says, in one line each, what makes the high ones high.
   - Those lines become the E-check anchors. The rubric must reproduce his ranking before anyone builds.
2. **Rewrite the contract for this surface.**
   - Add `mode: north-star` to DESIGN.md with the rewrites in section 2.
   - Mark Reference-Board.md:8 and Landing-References.md:8 as superseded for the landing page ("match their richness").
   - Drop the "Leave" entries that remove look rather than tells.
   - The current vault notes stay untouched until Sebastian approves the rewrite.
3. **Build a richness inventory for each reference.**
   - For each board shot, count what makes it rich: layers, floating UI elements, share of colour field, display type size, people scale, detail per UI card.
   - Each section's brief names its board target and the inventory to meet or beat.
4. **Build the demo before the page.**
   - Make the AI intake demo its own deliverable first, using real V4 strings and structure from `wt-states`: message, follow-up question, chips, card assembling, quote arriving, "Ops reviewed", proof.
   - Score it alone on E3 with Sebastian. It is the hero's centerpiece, not an add-on.
5. **Explore widely with no kit.**
   - Make 3–4 hero-plus-one-section concepts as static 1440 frames, built from scratch. Each must contain the demo, a person and a violet field.
   - Sebastian picks one from a blind side-by-side with the board at full resolution.
   - Only then build the full page. Below the hero, each section needs its own board target, and no two sections may share a composition.
6. **Extract the kit after approval.** The Landing Kit becomes a by-product of the approved north star. Re-score the kit's components in context, with no "not applicable = 2".
7. **Split the review into two roles that never mix.**
   - **(a) Impression reviewer.**
     - Sees only the page and the board, side by side at full resolution.
     - Gets no vault rules, no prior scores and no designer self-score.
     - Writes, *before measuring anything*: a gut score from 0 to 10, the three biggest gaps against the board, and what is missing (not what is too loud). Then scores E1–E8.
     - Use a different model, or at least a fresh context with no vault.
   - **(b) Hygiene auditor.** Runs the existing tooling (contrast, scanner, keyboard, motion). Pass/fail only. Every finding comes with a fix that keeps the richness.
8. **Founder checkpoint every round.** Ask Sebastian for one number and one sentence, from a side-by-side with the board, after every build round. No round may be called "final" or "approved" by the pipeline. Stop when he gives 8 or more and the parity cap lifts.
9. **Blind tests early.** Run Gates B and C (and the parity test) from round 1 onward with fresh people each round, not once at the end. Change Gate C's question from "trust most" to "which would you use, and which is most impressive".
10. **Hygiene last.** After the visuals are approved, run the scanner, contrast and motion passes. If a hygiene fix removes richness, the same pass must put equivalent richness back.

---

## Single most important recommendation
**Make the reference board the scorecard.** Delete the anchors that call Airtasker a 0. Turn the current 11 hygiene checks into pass/fail gates worth no points. Cap any page at 6/10 until Sebastian judges it equal to `airtasker-become-tasker`, `doordash-home-address-hero` and `uber-home-ride-form` in an unlabeled, full-resolution side-by-side. And require a live, multi-turn AI-intake demo in the hero before any round can score above 5. Until the score measures distance from the board, every round will polish a page toward the wrong target.
