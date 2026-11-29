---
tags: [hustlexp, design, components, landing]
---
# Landing Kit

Stage 6 of [[Landing Page]], 2026-11-23: the components the landing page is built from, as static specimens with every state, at 390 and 1440. These are study files: nothing ships, and the repo is unchanged. Open it: [landing-kit.html](09-Prototypes/kit/landing-kit.html). Links are inert. Grey dashed boxes are placeholders for content other sessions own: the hero photo and the night-sky video. The how-it-works frames carry the restyled product states from [[Product States v3]] (demo data).

Built from [[DESIGN]], [[Taste Principles]], the tokens ([[Color]], [[Type]], [[Shape and Depth]], [[Layout and Spacing]], [[Motion]], `tokens.css`) and [[Landing Copy Deck]] (revised 2026-11-24: one service-area line everywhere, no fee percentage). Structure comes from [[Landing References]]; nothing from a "Leave" column is used.

**How the page works.** Each component responds to its frame with container queries, so the phone and desktop versions sit on one page. The container thresholds are the content widths at the app's breakpoints: 576 = `sm` 640, 704 = `md` 768, 944 = `lg` 1024. In the app these become ordinary viewport breakpoints, because the repo has no container-queries plugin. The composer is the one exception: its bar switches on the composer's own width (480).

**Assets added to the vault for this** (copied from `dev`; [[Approved Assets]] already says they are here): `assets/fonts/manrope-variable.ttf` + OFL, `assets/hustlexp-mark.png`, and six 3D characters in `assets/characters/` (mover, cleaner, landscaper, assembler, painter, renovator). This also fixes the broken font and logo paths in the [[Footer Scene]] prototype.

## Checks
- **avoid-ai-design:** 0 findings. Three lines of the violet primary are marked `avoid-ai-design-ignore: C2` (default, pressed, loading), as DESIGN v3 says to.
- **Contrast, measured on rendered pixels:** the lowest is white on `#7C3AED` at 5.70:1. Placeholder text is 6.90:1 on the composer. The disabled label is 5.98:1. Dim text is 8.67–9.45:1, and body text is 11.7–16.8:1. The focus ring `#B69CFF` is 8.84:1 on canvas, 8.1:1 on cards and 6.45:1 on the composer. The media control is 15.4:1 over the poster.
- **Targets:** no live control is under 44px. Chips are 36px with a 44px hit area through `::after`. Desktop footer links are 40px with a 44px hit area.
- **Keyboard:** how-it-works headers take ArrowUp/Down (they wrap) plus Home and End, and Enter/Space opens one. FAQ Enter/Space toggles a row. In the composer, Enter submits and Shift+Enter adds a line.
- **Reduced motion:** every transition is off. The media frame shows the poster with "Play video" and no video element. Otherwise the video plays only while on screen.

## Buttons
![[kit-buttons-1440.png]]

| Variant | Spec | States |
|---|---|---|
| Primary | `#7C3AED`, white 16/700, 48px tall, padding 0 24, radius 7 | hover `#6D28D9`; pressed `#6D28D9` + scale 0.98 (120ms); focus 2px `#B69CFF`, offset 2; loading spinner + same label, `aria-busy`; disabled `night-soft #343139` + `#B5AFBD` |
| Secondary | transparent, 1px white/16%, `#F5F4F2` | hover `night #29272E`; pressed `#343139` + 0.98; focus ring; disabled as primary |
| Text link | `#B69CFF` 600, underline 1px at rest, offset 4, 44px hit area | hover text `#F5F4F2`; focus ring |

Reference: Uber (one solid button plus one underlined text link). The underline at rest is a change from [[Buttons]] (see Proposed token changes).

**Tailwind:** primary `inline-flex min-h-12 items-center justify-center gap-2 px-6 rounded-[7px] bg-xp-dark text-white font-bold transition-[background-color,transform] duration-[120ms] ease-[cubic-bezier(0.2,0,0,1)] hover:bg-[#6D28D9] active:scale-[0.98] focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-[#B69CFF] disabled:bg-night-soft disabled:text-night-ink-dim`. Secondary: swap the fill for `border border-white/[0.16] text-night-ink hover:bg-night active:bg-night-soft`. This replaces `.btn-primary`'s gradient, inset sheen, hover lift and 0.97 press in `index.css`.

## 1. Hero composer block
![[kit-hero-1440.png]]
![[kit-hero-first-screen-390.png]]

**Follows** Uber (short headline, the form is the hero, the photo drops on the phone) and Thumbtack (describe-your-project field with the place and the button inside one panel, and one reassurance line under it).

**Anatomy:** headline, the promise, then the composer. The composer is a textarea with a bar holding the service-area line and "Describe your task". Under the composer sits the reassurance line, "Nothing is booked until you approve it." (a substring of trust item 1 and FAQ 2). The label is visually hidden: "What can we help you with?". The placeholder is a copy-deck example: "Assemble my IKEA dresser this Saturday afternoon".

| Measurement | 390 | 1440 |
|---|---|---|
| Headline | 42/800, line 1.12, −0.04em, max 14ch, centred | 64 (`hero` token at 1440), left |
| Headline → promise | 12 | 16 |
| Promise | 16, line 1.55, `#D1CCD5`, max 34ch | 18 |
| Promise → composer | 24 | 32 |
| Composer | full width; `night #29272E`, 1px white/8%, radius 16 | 6 of 12 columns (588) |
| Textarea | 16/1.5, padding 16 16 8, min 80 | same |
| Bar | padding 8; the area line (14/1.5) stacks over a full-width button | from a 480px composer: area line left, button right, gap 16 |
| Composer → reassurance | 12 | 16 |
| Block | — | 12 columns: copy 1–6, photo 7–12, min height 640, centred vertically |

**States:**
- Hover: border white/16%.
- Focus-visible: 2px `#B69CFF` ring through `:has(textarea:focus-visible)`. It doesn't show when only the button has focus; the button has its own ring.
- Filled: text in `#F5F4F2`.
- Submitting: textarea read-only, button busy.
- Disabled: intake unavailable. Textarea and button disabled; the reason comes from the intake.

**Decision in the kit:** the landing button stays enabled when the composer is empty, because it opens /get-help and is the page's one primary. The muted-until-text rule stays on the /get-help Send.

**Tailwind:**
- Form: `w-full`.
- Composer: `rounded-2xl border border-white/[0.08] bg-night hover:border-white/[0.16] has-[textarea:focus-visible]:outline has-[textarea:focus-visible]:outline-2 has-[textarea:focus-visible]:outline-offset-2 has-[textarea:focus-visible]:outline-[#B69CFF]`.
- Textarea: `block w-full min-h-20 resize-none bg-transparent px-4 pt-4 pb-2 text-base leading-6 text-night-ink placeholder:text-night-ink-dim focus:outline-none`.
- Bar: `grid gap-3 p-2 sm:grid-cols-[minmax(0,1fr)_auto] sm:items-center sm:gap-4`.
- Area line: `px-2 text-sm text-night-ink-muted`.
- Headline: `text-hero max-w-[14ch] text-balance`.
- This replaces `hx-landing-composer` (conic shimmer, glow shadows, 26px radius) in `ConversationParts.tsx` for the landing size. `Hero.tsx` loses the eyebrow, the violet "handled." and the arrow "Flow" CTA.

## 2. Trust line strip
![[kit-trust-1440.png]]
![[kit-trust-390.png]]

**No reference exists for this, so it was designed from the principles.** It is three promises from the copy deck, each a title plus one line, under one hairline. It has no icons, numbers, card fill or violet. It reads as fine print set large, not as a feature grid. It isn't interactive, so it has no states.

| Measurement | 390 | 768 | 1440 |
|---|---|---|---|
| Layout | stacked, gap 24 | 3 columns, gutter 16 | 3 columns (4/4/4), gutter 24 |
| Hairline → titles | 24 | 32 | 32 |
| Title | 16/800, line 1.375, −0.01em, `#F5F4F2` | same | same |
| Title → line | 4 | 4 | 4 |
| Line | 16/1.55 `#D1CCD5`, max 34ch | same | same |

At 768 each column is about 224px wide, so the lines run four to five lines deep. It is still readable, but the north star should check it next to the hero.

**Tailwind:** `ul.grid gap-6 border-t border-white/[0.08] pt-6 md:grid-cols-3 md:gap-4 md:pt-8 lg:gap-6`; `h3.text-base font-extrabold leading-[1.375] tracking-[-0.01em]`; `p.mt-1 max-w-[34ch] text-night-ink-muted`.

## 3. Service entry: tiles and chips
![[kit-services-1440.png]]
![[kit-services-390.png]]

**Follows** Uber (the 3×2 phone grid of an object plus a label, and the dark desktop cards with the title and action on the left and one lit object on the right) and TaskRabbit (chips that start a request). The order is the hierarchy: six tiles with a 3D character, then the other six of the twelve confirmed services as quieter chips. Every tile and chip is a link.

| Part | 390 | 1440 |
|---|---|---|
| Heading | "What can we help you with?" `h1` (32) + the service-area line (14) 12 below | `h1` at 43; line 12 below |
| Heading → tiles | 32 | 48 |
| Tiles | 3 columns, gap 12; card `#15121B`, 1px white/8%, radius 10; padding 12 8 16; character 64; label 14/700, centred | 3 columns, gap 24; min height 144; padding 16 16 16 24; title 16/700 + "Get a quote" 14/600 `#D1CCD5`, left; character 112, right |
| Tiles → chips | 16 | 24 |
| Chip | 36px (44px hit area), padding 0 16, pill, 1px white/16%, 14/600, gap 8, wraps | same |

**States:**
- Tile hover: `night` fill and white/16% border. Pressed: `night-soft`. Focus: ring. Colour only, never a lift.
- Chip hover: `night`. Pressed: `night-soft`. Focus: ring.
- A disabled state is left out on purpose: unavailable categories aren't shown.

**Tailwind:**
- Tile: `grid justify-items-center gap-2 rounded-card border border-white/[0.08] bg-[#15121B] px-2 pt-3 pb-4 text-center transition-colors duration-[120ms] hover:border-white/[0.16] hover:bg-night active:bg-night-soft lg:grid-cols-[minmax(0,1fr)_auto] lg:min-h-36 lg:py-4 lg:pl-6 lg:pr-4 lg:text-left`.
- Chip: `relative inline-flex min-h-9 items-center rounded-pill border border-white/[0.16] px-4 text-sm font-semibold hover:bg-night after:absolute after:inset-x-0 after:-inset-y-1`.
- Uses the existing `Service3DIcon` characters.

**Gap:** the hrefs use `/get-help?service=<slug>` as a stand-in. No pre-fill route exists yet. [[Kit Lab 1]] proposed `/get-help/build?group=`, read by `TaskBuilderStart`.

## 4. How-it-works step frame
![[kit-how-1440.png]]
![[kit-how-390.png]]

**Product states (2026-11-24).** The frames hold the three landing crops from [[Product States v3]] (`09-Prototypes/product-states-v3/states.html`), with demo data:
- step 1: intake, the typed request plus its request card;
- step 2: the quote card with the price details open;
- step 3: proof ready, with the demo photo. "Scheduled" isn't used.

How they're ported:
- The markup and CSS are copied into the kit, not iframed. The classes are prefixed `ps-` because the kit already has `.composer`, `.btn` and `.step`. The markup lives in three `<template>`s that the kit clones into each slot.
- Only the narrow layout is copied; every slot is under that file's 560 breakpoint.
- Each crop is `inert` inside a `role="img"` wrapper with one description, for example "Product state: a quote from a local business, with the price details open".
- **Their buttons use the secondary style** ("Send", "Choose Demo Assembly Co."), which is option (a) of the product-states open question 1. The section has 0 violet buttons, so the hero primary stays the page's one violet button. The quote crop's "Price details" stays a `#B69CFF` link.

**Static frame** (Airtasker: one step, one screen; copy first, as in the product-states frame).
- The frame is the work surface `#0B0A14` with a 1px white/8% border and radius 10.
- Inside it, in order: the step title in the `h2` token (21/24/26), then the copy-deck line (16, `#D1CCD5`, max 34ch), then the product card (`#15121B`).
- At 1440 the three frames use CSS subgrid, so the titles, lines and crops start on the same lines. Any leftover height falls at the bottom of the shorter frames: the intake crop is about 130px shorter than the quote crop.

| Measurement | 390 | 768 | 1440 |
|---|---|---|---|
| Frame padding | 16 | 20 | 24 |
| Title → line | 8 | 8 | 8 |
| Line → product state | 24 | 24 | 24 |
| Grid | stacked, gap 12 | stacked, gap 16 | 3 columns, gap 24, subgrid rows |
| Crop width | 316 (314 in the 390 phone frame) | — | 334 |

"Try the demo" (text link) sits once at the end, 24 / 32 below.

**Interactive variant** (Mercury, plus Thumbtack's active-step pattern). An accordion list on the left (columns 1–5) drives the product state on the right (columns 7–12, crop width 538). On phones the state opens inside the open step.

- All three states sit in one grid cell. The inactive ones are `visibility: hidden` and `aria-hidden`, so the section keeps the height of the tallest state and nothing below it jumps when the step changes. The visible frame hugs its own content and is aligned to the top.
- Step headers are 18/700 buttons, min height 56, with hairlines between them. Closed headers are `#B5AFBD`; open and hover headers are `#F5F4F2`.
- The open step shows its line, and the state cross-fades in 200ms.
- One step is open at a time. Each header is an `h3 > button[aria-expanded]` with `aria-controls` naming its line and the stage. The stage is `aria-live=polite` and labelled by the open header.
- Keyboard: Up/Down (wrapping), Home and End.
- Nothing advances on its own.

**Checks on the crops (rendered pixels):**

| Text | Contrast |
|---|---|
| "Available" pill | 8.96:1 |
| Secondary Send on the composer | 13.4:1 |
| Secondary Choose on the card | 16.8:1 |
| Price details link | 8.10:1 |
| Fine print | 8.67:1 |
| Step line on the frame | 12.5:1 |

Every crop is inert, and the section has 0 violet buttons. The scanner finds 0.

**Tailwind:**
- Static frames: `rounded-card border border-white/[0.08] bg-[#0B0A14] p-4 md:p-5 lg:p-6 lg:grid lg:row-span-3 lg:grid-rows-subgrid` (Tailwind 3.4 has `grid-rows-subgrid`).
- Interactive variant: stage `lg:col-span-6 lg:col-start-7`, list `lg:col-span-5`. Use `lg:hidden` for the inline phone panel and `hidden lg:block` for the stage. Stack the states with `grid [&>*]:[grid-area:1/1]`, and use `invisible` for the inactive ones. Fade with `motion` (opacity only, 200ms, `[0.2,0,0,1]`).
- Product states: the React versions of these crops come from the product-states work, with an `illustration` prop that renders buttons as secondary and sets `inert`.

**Heading:** "How it works", added to [[Landing Copy Deck]] on 2026-11-24.

## 5. FAQ row
![[kit-faq-1440.png]]

**Follows** Ramp: a plain heading, hairline rows, a chevron in a small square. The five questions and answers are word for word from the copy deck (the fee answer gives no percentage).

| Measurement | 390 | 1440 |
|---|---|---|
| Layout | heading, then list, 32 apart | 4/8 columns (heading 1–4, list 5–12) |
| Row | min 64, padding 16, question 16/600 | min 72, padding 24, question 18/600 |
| Chevron | 32 square, radius 6, 1px white/16%, 16px icon | same |
| Answer | 16/1.55 `#D1CCD5`, max 60ch, padding 0 48 24 0 | same; open question padding-bottom 12 |
| Dividers | white/16% | same |

**States:** default; hover (chevron square goes to `night` with white icon); focus-visible (ring on the whole row); pressed (`night-soft` square); open (chevron rotates 180° in 200ms, answer fades in 200ms). Several rows can be open. The markup is `h3 > button[aria-expanded][aria-controls]` + `div[role=region][aria-labelledby][hidden]`.

**Tailwind:** `button.flex w-full min-h-16 items-center justify-between gap-4 py-4 text-left font-semibold md:min-h-[72px] md:py-6 md:text-lg`; chevron `grid size-8 place-items-center rounded-field border border-white/[0.16] group-hover:bg-night`. This replaces `FAQ.tsx`'s eyebrow, its "Questions, answered." heading, the violet open colour and the `translateX` hover.

## 6. Footer link block under a framed card
![[kit-footer-1440.png]]
![[kit-footer-390.png]]

**Follows** the [[Footer Scene]] card (PR #33) with the link block re-set on Linear and Moov:
- brand and service area on the left, three short columns, muted links;
- one legal row, with the copyright and "HUSTLR LLC" on the left and Privacy and Terms on the right (Moov);
- a placeholder strip where the night-sky video goes. It reuses the media frame's control and reduced-motion poster.

| Measurement | 390 | 768 | 1440 |
|---|---|---|---|
| Strip | 1470:630 | 5:2 | 3:1 |
| Body padding | 32 20 0 | 40 32 0 | 40 40 0 |
| Layout | brand, then 2 columns of links | 3 columns of links | brand 2fr, links 3fr, gap 48 |
| Brand | mark 36 + "HustleXP" 20/800 | same | same |
| Area line | 15/1.6 `#D1CCD5`, max 34ch, 12 below the brand | same | same |
| Group heading | 14/600 `#F5F4F2`, 4 above the links | same | same |
| Link | 15 `#D1CCD5`, 44 tall | same | 40 tall, 44 hit area |
| Legal row | 13 `#B5AFBD`, hairline, padding 16 / 24, stacked | in one row | same |

**States:** link hover goes to `#F5F4F2` (colour only, 120ms); focus shows the ring.

**Changes from PR #33:**
- Privacy and Terms move into the legal row.
- The description is now the confirmed service-area line.
- "Built for real work in real places." and "Based in Redmond, WA" are left out (Moov keeps that row to policies).
- "Start earning" is left out (the open question on the Footer Scene note).
- The business link reads "Register your business", the copy deck's label (PR #33 has "Register a service business").

**Tailwind:** keep `.hx-product-footer-*` from PR #33, but change `.hx-product-footer-meta` to `justify-between` with a policies group, and use `lg:min-h-10 lg:after:-inset-y-0.5` on links.

## 7. Media frame for the montage
![[kit-media-1440.png]]
![[kit-media-390.png]]

**Follows** Square: one rounded frame inside the page margin with one small control and nothing else. The heading "Real jobs, done by local businesses." (`h2` token), per the copy deck (Sebastian's decision 2026-11-24). No names, captions, quotes or ratings on anyone in the clips.

| Measurement | 390 | 768 | 1440 |
|---|---|---|---|
| Frame | 16:9 | 5:2 | 3:1 (matches the 1470×490 video) |
| Frame style | `#15121B` behind, 1px white/8%, radius 10, `object-fit: cover` | same | same |
| Heading → frame | 32 | 32 | 48 |
| Control | bottom-left, inset 12 | 12 | 24 |

The control is a pill 44 tall, padding 0 16 0 12, 1px white/16%, fill `rgba(21,18,27,0.88)` with no blur, a 16px icon and a 14/600 label: "Pause video" / "Play video", the strings from PR #33.

**States:**
- Playing ("Pause video"); paused, or reduced motion ("Play video").
- Hover: solid `night` fill. Pressed: scale 0.98. Focus: ring.

**Behaviour:**
- `preload=none` with the poster. The video element is created when the frame is within one screen (`rootMargin: 100%`).
- It plays only while at least 50% of the frame is visible, and a user's pause stays paused.
- If autoplay is blocked, it shows "Play video".
- Under reduced motion it shows only the poster, and "Play video" lets the user opt in.
- The video is `aria-hidden`, with no caption and no claim.

**Tailwind:** `relative overflow-hidden rounded-card border border-white/[0.08] bg-[#15121B] aspect-video sm:aspect-[5/2] lg:aspect-[3/1]`; control `absolute bottom-3 left-3 lg:bottom-6 lg:left-6 inline-flex min-h-11 items-center gap-2 rounded-pill border border-white/[0.16] bg-[rgba(21,18,27,0.88)] pl-3 pr-4 text-sm font-semibold hover:bg-night active:scale-[0.98]`.

**Check:** at 390 the 16:9 crop shows the middle 59% of each 3:1 shot. The kit only checked the poster (the fence shot); check the four other shots at 390 before shipping.

## Scorecard
Scored with [[Quality Scorecard]] on the 390 and 1440 shots. 0/1/2 per check: #1 reference, #2 hierarchy, #3 violet, #4 system fidelity, #5 no tells, #6 truthful copy, #7 real imagery, #8 product as illustration, #9 accessibility, #10 mobile first screen, #11 motion. Checks that don't apply to a component score 2 when nothing in it breaks the rule. A value counts as system-faithful when it is a token or is listed under Proposed token changes.

| Component | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | Total | Score |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Buttons | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 22 | 10.0 |
| Hero composer block | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 21 | 9.5 |
| Trust line strip | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 21 | 9.5 |
| Service entry | 2 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 21 | 9.5 |
| How-it-works frame | 2 | 2 | 2 | 1 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 20 | 9.1 |
| FAQ row | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 22 | 10.0 |
| Footer link block | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 22 | 10.0 |
| Media frame | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 21 | 9.5 |

No 0 anywhere; every component is at or above the 8.5 bar. The lowest checks:
- **Hero #1:** the photo is a placeholder, so it can't be fully judged next to Uber.
- **Trust #1:** there is no reference. It is quieter than Thumbtack's block, by design.
- **Service #4:** the phone tile padding (12 8 16) is on the 4px scale but not in the card-padding row. 16 all round crowds a 109px tile, so a tile row is proposed below.
- **How-it-works #4:** the crops bring their own local values: the composer's 17px radius and 10px padding, the 24px pill, the 6px tracker gap and 12px tracker labels (the label size is 13). [[Product States v3]] already lists these to raise. **#7:** the demo proof photo isn't in [[Approved Assets]] yet (its origin isn't recorded). Before the change it scored 8.6, with the placeholders and the missing heading.
- **Media #7:** the 16:9 phone crop is unchecked on four of the five shots.

## Proposed token changes
1. **Focus ring on dark:** `tokens.css` has `--hx-focus-ring: #7c3aed`, but DESIGN, Color and Buttons use `#B69CFF`. Add `--hx-focus-ring-night: #b69cff`, or change the value for dark surfaces.
2. **Missing colour tokens** that the notes already use: `--hx-signal-hover #6d28d9`, `--hx-link #b69cff`, `--hx-surface-card #15121b`, `--hx-border-night rgba(255,255,255,.08)`, `--hx-border-night-strong rgba(255,255,255,.16)`.
3. **Motion:** `tokens.css` has `--hx-ease-out cubic-bezier(0.16,1,0.3,1)` and `--hx-flow-time 650ms`, which contradict [[Motion]]. Add `--hx-ease-standard cubic-bezier(0.2,0,0,1)` and `--hx-dur-fast 120ms` / `-base 200ms` / `-slow 320ms`, and retire the other two.
4. **Spacing scale:** add **20 and 40**. The table in [[Layout and Spacing]] already uses them (card padding and section heading at 768, `container-xp` padding), but the scale list omits them. Expose the scale as `--hx-space-*`.
5. **Composer radius:** `--hx-radius-composer: 16px`. Today it is 26px, and [[Shape and Depth]] names no value. 16 is concentric with the 7px button at an 8px inset.
6. **Type roles** the kit needed:
   - `lead` 1.125rem/1.55: the promise, FAQ questions and step headers at md and up; `text-lg` in `Hero.tsx` today.
   - `title` 1rem/800/line 1.375/−0.01em: trust titles and tile titles.
   - `small` 0.875rem/1.5: the area line, reassurance, chips and the media control.
   - `link-list` 0.9375rem: footer links and description, from PR #33.
7. **Layout rows to add:**
   - card title → its line: 4 (trust, tiles) and 8 (step card);
   - product state → step title: 16 / 16 / 24;
   - phone service tile padding: 12 8 16;
   - chip gap: 8; tiles → chips: 16 / 24 / 24.
8. **Disabled button:** `night-soft #343139` fill with `#B5AFBD` text (5.98:1). It replaces the repo's `#23163a` at 42% white and the 60% opacity.
9. **Media control surface:** `--hx-overlay-control rgba(21,18,27,0.88)`, already in PR #33.
10. **[[Buttons]] note, not a token:** the text link is underlined at rest (1px, offset 4), and hover changes the text to `#F5F4F2`. A hover-only underline fails WCAG 1.4.1 when the link sits inside body text.

## Open questions
- **Pre-fill route:** tiles and chips need `/get-help?service=` (or Kit Lab 1's `/get-help/build?group=`) to start a request with the service filled in. Should the composer text carry over to /get-help too (location state)?
- **Hero:** should the landing composer always be enabled (the kit's choice)? Is there room for the hero text link ("Try the demo"), which the kit leaves to How it works? And is the photo full-bleed behind the copy (today) or in a right-hand frame (Uber)? That is the north star's call.
- **Footer [decided 2026-11-24]:** "Start earning" dropped, Privacy and Terms in the legal row, "Built for real work in real places." dropped, business link "Register your business". PR #33 needs the same change.
- **Demo data on the landing page:** the crops show "Demo Assembly Co." and the demo's $96.75 quote. That's fine as an illustration of a quote, but the proof photo needs an [[Approved Assets]] entry first.
- **Static or interactive How it works?** The static frames show all three states at once at 1440 (Airtasker); the interactive one shows one at a time (Mercury). The north star should pick one.
- **Which six services get tiles?** The kit uses the six that have a matching 3D character (moving, cleaning, lawn, assembly, painting, drywall).

Related: [[Landing Page]] · [[Landing References]] · [[Buttons]] · [[Composer Input]] · [[Cards and Tiles]] · [[Chips and Pills]] · [[Footer Scene]] · [[Kit Lab 1]]
