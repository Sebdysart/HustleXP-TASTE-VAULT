---
tags: [hustlexp, design, principles, review]
---
# Quality Scorecard

> **For the landing page, the Excellence Scorecard in [[North Star Mode]] replaces this score.** These 11 checks become pass/fail hygiene gates worth no points (2026-11-24: this scorecard gave a page Sebastian rated 4/10 a 22/22).

How every design output is judged: by Claude reviewing a build session, and by a build session checking itself before it reports. It replaces ad-hoc "6.5 out of 10" ratings. Score each check from screenshots at 390 and 1440 (plus 768 for layouts).

**Scoring:** each check is 0 (fails), 1 (mostly) or 2 (fully). The total out of 22 is divided by 2.2, giving a score out of 10.
**Ship bar:** **8.5 or more, with no 0 on checks 1, 6, 7 or 9.** Below that, the report lists the lowest checks and what would raise them.

| # | Check | 2 means | Evidence |
|---|---|---|---|
| 1 | **Reference test** | Placed next to the matching section in [[Landing References]] (or [[Reference Board]] pin), it looks as considered: nothing looks cheaper, busier or more templated. Score each section; the page gets its lowest section | Side-by-side screenshot |
| 2 | **Hierarchy** | Squinting, one thing leads (headline or primary action), then content, then chrome | 390 and 1440 screenshots |
| 3 | **Violet discipline** | Violet only on the primary action, links and focus; at most one violet button per screen. Count violet text, fills, borders, glows and icons. Don't count the logo, the Pro tier, or a page background Martin set | Count per screen |
| 4 | **System fidelity** | Type, colour, radius and spacing come only from [[Type]], [[Color]], [[Shape and Depth]] and [[Layout and Spacing]]; gaps are on the scale (within 2px) | Measured gaps, computed styles |
| 5 | **No tells** | avoid-ai-design P0 = 0 and no file with a stack of 3 or more; P1 not higher than before; no visual tell from [[AI Slop Tells]] | Scanner output |
| 6 | **Truthful copy** | Every string comes from [[Landing Copy Deck]] or verified UI strings; no unbacked number, rating or claim | Copy diff |
| 7 | **Real imagery** | Only approved assets; no logos or garbled text; generated people never named, quoted or presented as real; one consistent look per page | [[Approved Assets]] check |
| 8 | **Product as illustration** | Product shown as real states built in code ([[Product States]]), not icons, fake mockups or screenshots of UI | Component list |
| 9 | **Accessibility** | WCAG AA on rendered pixels (text over images too), visible 2px focus ring, 44px targets, reduced motion respected. Any content text under its ratio is a 0 | Measured ratios, keyboard pass |
| 10 | **Mobile first screen** | At 390×844: headline, primary action and what we do visible without scrolling; no dead gap (a band taller than 64px with nothing to read or press) | 390 screenshot |
| 11 | **Motion** | Only feedback, state changes and at most one hero moment; on the [[Motion]] scale; nothing loops that shouldn't | Animation list |

## How to report a score
```
Score: 8.6 / 10 (19/22). Lowest: #1 reference test 1/2 (the trust line looks heavier than DoorDash's), #4 system fidelity 1/2 (44px gap between hero and trust line, off the scale). To raise: ...
```

## Gates for 10/10
The 11 checks decide whether a design ships (8.5 or more). A **10/10** also needs these five gates, which the checks can't measure from screenshots:

| Gate | Pass means | How |
|---|---|---|
| A. Logo swap test | With another company's logo in the nav, the page still reads as HustleXP: lit-means-active, the colour roles, the dusk-to-night arc, the bookshelf story | Reviewer swaps the mark in a copy of the page and writes one paragraph ([[Brand from the Mark]]) |
| B. Blind AI test | 0 of 5 people say any part looks AI-made | Show the full page at phone and desktop to 5 people who haven't seen it. Ask only: "Does any part of this look AI-made? Which part?" Record answers verbatim |
| C. Blind ranking | Our sections land in the top half, and nobody picks ours out as "the odd one" | For hero, how it works, FAQ and footer: mix our section with 3 references from [[Landing References]], unlabelled, same width. Ask 5 people to rank by "which company would you trust most with a job at your home?" |
| D. Speed and stability | Lighthouse (mobile) performance 95+, accessibility 100, CLS 0, LCP under 2.5s | On the built page only (after the north star is approved) |
| E. Intake | Intake completion rate up against today's page | After launch: intake starts and completions, two weeks before and after |

Gates B and C use the same 5 people in one sitting (about 15 minutes each). Run them on round 3 of the north star, not earlier: people only see a fresh page once.

## Anchors
Worked examples, so two sessions give the same page the same score. Each check has a 0, a 1 and a 2, and each points to a real image. HustleXP shots are in `01-Principles/scorecard-anchors/`, taken 2026-11-24 from `dev` at `a0c8dc7` running locally (Playwright, Chrome, 390×844 and 1440×900). Reference shots are in `05-References/landing/`.

A reference scored here is scored as if we shipped it in our style. Thumbtack's stats row may be true for Thumbtack. On our page it's a 0 on check 6.

### The current landing page: 6 / 22, 2.7 / 10
Fails the ship bar: 0 on check 9.

![[anchor-hx-home-1440-full.webp]]
Phone: [[anchor-hx-home-390-full.webp]] · first screens: [[anchor-hx-home-390-first.webp]] · [[anchor-hx-home-1440-first.webp]]

| # | Check | Score | Why |
|---|---|---|---|
| 1 | Reference test | 1 | The hero has Uber's structure: short headline, one solid button, a real photo. The eyebrow, the violet word and the arrow make it busier. How it works has Mercury's structure (list left, product right) but sits on a bright violet field. The FAQ is close to Ramp's |
| 2 | Hierarchy | 1 | The hero leads at both widths. In How it works at 1440 the violet shader is brighter than the heading, so the background leads |
| 3 | Violet discipline | 0 | Violet eyebrows (4), the violet headline word, the active step's border, glow, stripe and number, violet icons and labels in the showcase |
| 4 | System fidelity | 0 | Radii 14, 20, 16 and 12 against a 6 / 7 / 10 system. Gaps of 18, 21, 26, 30 and 86. Text is white at 25–85% instead of the ink tokens. The hero doesn't use `text-hero` |
| 5 | No tells | 0 | Scanner: P0 1 (C1 gradient, `HowItWorks.tsx`), and `HowItWorks.tsx` has a stack of 6 (template). Visual: tracked caps eyebrows, the accented word, an arrow in the button, sparkle icon, middle dots, the shader |
| 6 | Truthful copy | 1 | No invented numbers or ratings. But it keeps three strings the [[Landing Copy Deck]] replaces: the eyebrow, "How do workers get paid?" and the footer's area line |
| 7 | Real imagery | 1 | The hero photos are kept assets (DESIGN → Keep), with no logos or garbled text. On phones the static photo crops its subject out and shows a blurred empty room. The shader is a second look on the same page |
| 8 | Product as illustration | 1 | How it works shows a request summary built in code. It's a one-off mock (the code calls it "illustrative UI, not product state"), with an "AI" sparkle badge, not the real [[Product States]] components |
| 9 | Accessibility | 0 | "handled." 1.9:1, the phone eyebrow 2.1:1, inactive step labels 3.8:1, 10px showcase labels 3.1:1, footer legal row 3.7:1. The shader and the hero rotation ignore reduced motion |
| 10 | Mobile first screen | 1 | Headline, line and button are on the first screen. Above them is 267px of blurred photo with nothing to read or press |
| 11 | Motion | 0 | Four things loop: the shader, the hero photo rotation (every 8s), the intake demo retyping, and a pulsing caret. The hero button runs 650–800ms on an overshoot curve |

To raise it: fix the contrast failures and stop the shader and photo rotation under reduced motion (check 9), then do DESIGN pass 1 (eyebrows, the violet word, arrows, gradient stripe, step glow). Those two alone move checks 3, 5 and 9 off 0.

### What 0, 1 and 2 look like
**1. Reference test** (put the two images side by side)
- 2: as considered as the reference. ![[ref-hero-uber-1440.webp]] is the bar: one headline, one input, one solid button and one text link, photos to the side, nothing else.
- 1: the same structure, a few extra things. ![[anchor-hx-hero-1440-crop.webp]] next to Uber: same parts, plus an eyebrow, a violet word and an arrow in the button.
- 0: a louder, templated look the reference doesn't have. A hero built like ![[ref-hero-airtasker-1440.webp]] (giant illustrated type, sparkles, a counts row) next to Uber.

**2. Hierarchy** (squint)
- 2: one thing leads, then content, then chrome. ![[ref-faq-ramp-1440.webp]]: the heading, then four equal rows.
- 1: the lead is right but something else competes. ![[anchor-hx-howitworks-1440.webp]]: the heading leads, but the violet field behind it is as loud as the heading.
- 0: nothing leads. ![[ref-services-angi-1440.webp]] as a section on its own: eleven icons of equal weight, no heading, no action.

**3. Violet discipline** (count violet things per screen; for references, count the brand colour)
- 2: the brand colour does one job. ![[ref-hero-uber-1440.webp]]: one solid button, one text link.
- 1: one button, but the colour also does one other job. ![[ref-trust-wise-1440-1.webp]]: lime is the button and the highlighted row.
- 0: two solid buttons on one screen, or violet as decoration in three or more places. ![[ref-hero-airtasker-1440.webp]] has two solid blue "Post" buttons. ![[anchor-hx-howitworks-1440.webp]] has violet in the eyebrow, active step, labels and icons.

**4. System fidelity** (computed styles and measured gaps)
- 2: one row height, one hairline, one radius. ![[ref-faq-ramp-1440.webp]]: four rows of the same height, the same divider, the same chevron box.
- 1: up to three values off the system on a screen. ![[anchor-hx-faq-1440.webp]]: equal 84px rows and one divider, but the heading is off the type scale (53px, line height 1.02) and the intro sits 20px under it, where the table says 16.
- 0: components set their own values. ![[anchor-hx-howitworks-1440.webp]]: radii 14, 20, 16 and 12, custom shadows, white at five different alphas.

**5. No tells** (scanner, then the [[AI Slop Tells]] screenshot list)
- 2: P0 0, no file stacked 3 or more, nothing on the visual list. ![[ref-faq-ramp-1440.webp]].
- 1: P0 0, one or two P1 tells. ![[ref-trust-wise-1440-1.webp]] rebuilt in our style keeps an all-caps display headline (SD4). Otherwise it's clean.
- 0: any P0, or a stack of 6. ![[anchor-hx-howitworks-1440.webp]]: purple gradient stripe (C1, P0), tracked caps, sparkle, arrow on the link, middle dots.

**6. Truthful copy** (every string against the [[Landing Copy Deck]])
- 2: every string is in the deck or is a verified UI string. ![[ref-faq-ramp-1440.webp]]: plain questions, no claims.
- 1: nothing false, but strings the deck has replaced. ![[anchor-hx-faq-1440.webp]]: "How do workers get paid?" (the deck says businesses, not workers).
- 0: any number, rating or guarantee we can't back. ![[ref-hero-thumbtack-1440.webp]] on our page: "4.9 from 15M+ reviews", "300K+ local pros".

**7. Real imagery** (against [[Approved Assets]]; DESIGN → Keep counts as approved)
- 2: approved photos, one look, the subject visible at every width. ![[ref-hero-thumbtack-1440.webp]]: one real room, one light, with a caption that says what it shows.
- 1: approved photos, but a crop loses the subject or a second look creeps in. ![[anchor-hx-home-390-first.webp]]: the phone hero is a blurred empty room.
- 0: unapproved or generated-looking art, logos, garbled text, or a mascot. ![[ref-hero-airtasker-1440.webp]] on our page.

**8. Product as illustration** (score only sections that should show the product: hero, trust, how it works)
- 2: real product UI, with real fields and real numbers. ![[ref-trust-wise-1440-1.webp]]: the actual calculator, fees named, total in bold.
- 1: built in code, but a one-off mock, not the real component. ![[anchor-hx-howitworks-1440.webp]]: the request summary is a bespoke card with an "AI" sparkle.
- 0: icons, illustrations or a screenshot of the UI instead of the UI. ![[ref-hero-airtasker-1440.webp]].

**9. Accessibility** (measure the rendered pixels, not the tokens)
- 2: every text passes its ratio, focus is visible, targets are 44px, reduced motion stops everything. ![[anchor-hx-faq-1440.webp]]: questions 11:1 or more, intro 5.3:1, each row is an 84px button with a 2px ring.
- 1: all content text passes, but one smaller thing is off: a target under 44px, a ring under 3:1, or a reading within 0.2 of the limit. The header in ![[anchor-hx-home-1440-first.webp]]: "Sign in" 4.6:1 over a changing photo, "Post a task" 40px tall.
- 0: any content text under its ratio, or motion that ignores reduced motion. ![[anchor-hx-steps-390.webp]]: inactive labels 3.8:1, step numbers 2.2:1. ![[anchor-hx-footer-1440.webp]]: legal row 3.7:1, "Based in Redmond, WA" 2.6:1. Also Thumbtack's line over the photo, ![[ref-hero-thumbtack-1440.webp]]: 3.7–4.1:1 for 15px text.

**10. Mobile first screen** (390×844, no scrolling)
- 2: the action is the first screen. [[ref-hero-uber-500.webp]]: headline and the form, nothing above them.
- 1: everything is there, but there's a dead band. ![[anchor-hx-home-390-first.webp]]: 267px of empty photo above the copy. ![[anchor-hx-get-help-390-first.webp]]: about 240px of nothing between the composer and "Or browse services", so no service shows.
- 0: the headline or the primary action is below the fold. No shot yet: none of our pages or the references do this today. Add the first one you find.

**11. Motion** (list every animation on the page; record the hero)
- 2: only feedback and state changes, plus at most one hero moment. ![[motion-doordash-address-focus.mp4]]: focusing the input opens a list in place and nothing else moves. (The clip's timing isn't real; judge what moves.)
- 1: nothing loops, but durations or easings are off the scale. ![[anchor-hx-faq-1440.webp]]: the FAQ opens in 300ms on its own curve and animates its height (`grid-template-rows`).
- 0: anything loops that shouldn't, or bounces. Home today: shader, photo rotation, retyping demo, pulsing caret, and an overshoot on the hero button ([[Motion]] → Remove).

### Rules that settle disagreements
- Score the worst screen and the worst section, not the average.
- A reference only anchors the checks it shows. Leave the rest blank.
- If two scores are both defensible, take the lower one and say why in one line.
- Re-shoot the anchors when the page changes. Name the commit in the file names or here.

Related: [[Taste Principles]] · [[Design Skills]] · [[Landing References]] · [[Layout and Spacing]]
