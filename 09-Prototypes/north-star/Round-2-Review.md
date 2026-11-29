---
tags: [hustlexp, design, prototype, landing, review]
---
# North star, round 2: independent review

Reviewed 2026-11-24. The page is `09-Prototypes/north-star/r2/index.html`. I checked it against [[Quality Scorecard]], [[Brand from the Mark]], [[Voice in UI]], [[AI Slop Tells]], [[Landing Page]], [[Landing Copy Deck]] (as updated 2026-11-24), [[Landing References]] and [[Round-1-Review|the round 1 fix list]].

I captured everything myself with Python Playwright and Chrome, serving the vault through request routing:
- 390×844 (2x), 768, 1024, 1280 and 1440×900, as full pages and first screens;
- the strike at 0, 0.8, 1.6 and 2.5 s and finished, timed from navigation;
- a click into the composer at 0.8 s, a custom task typed, the field cleared again, and empty and filled submits;
- every width under `prefers-reduced-motion`;
- a logo-swap copy, served from memory and never written to the vault;
- photo-placement trials for open point (a).

Captures, scripts and measurements are in `/home/claude/north-star/review-r2/`. I didn't use the designer's measurements.

## Verdict
**Score: 9.1 (20/22), not the self-scored 22/22. That's the same number as round 1, but for different reasons.** Every round 1 fix the designer could make has landed. Two new problems take the two points:
- **Check 6 (truthful copy), 1 at both widths.** The trust band's first promise now says each quote shows "the full price, HustleXP platform fee included, before you choose". Two screens later, the page's own quote card says "Quote before tax" and "Your final amount is confirmed at checkout, before you pay". The quote doesn't show the full price: sales tax comes later. The sentence comes from the deck as updated today, so the designer followed the deck correctly. It still contradicts the product on the same page, and the tie-break rule says to take the lower score.
- **Check 1 (reference test), 1 on desktop, in How it works at 1280 and up.**
  - Steps 2 and 3 are framed cards that end on the same line. Step 1 is an unframed bubble, a line and a card.
  - Step 1's state ends 116px higher, and its bubble starts 58px in from the column edge.
  - Next to Ramp's two equal cards, the first column looks unfinished. Round 1's brief asked for "no empty bottoms", and this is one.

  Round 1 scored this section 2. The layout hasn't changed, so here I'm stricter than round 1, and I'm saying so.

**Is it ready to be approved as the north star? Not yet, but it's close.** Two small changes would make it 22/22:
1. A one-word deck decision from Sebastian ("full price").
2. One CSS change: frame step 1 like steps 2 and 3.

Neither needs a redesign. After those, I'd approve it and run Gates B and C on round 3, as the scorecard plans.

## Scores
Each check is scored per section at 390 and 1440 (768, 1024 and 1280 checked as well), using the anchors. Where two scores were defensible, I took the lower one and say why.

| # | Check | 390 | 1440 | Lowest section and why |
|---|---|---|---|---|
| 1 | Reference test | 2 | **1** | How it works at 1280+. Step 1's state is unframed beside two framed cards, ends 116px short, and its bubble is indented 58px, so the column has two left edges. Ramp's two cards share tops, bottoms and frames. The phone accordion is a 2 |
| 2 | Hierarchy | 2 | 2 | Headline, then the composer with its one violet button, then the lit card. The three blown-out pendants are still the brightest pixels in the 1440 frame, but they sit to the right of the headline, not on it |
| 3 | Violet discipline | 2 | 2 | Measured in half-screen steps: one violet fill on the first two half-screens and none after. Lavender appears only on the ready card's edge, "Price details", "Try the demo" and the focus rings |
| 4 | System fidelity | 2 | 2 | Computed styles: 0 paddings, margins or gaps off the 4…128 scale at any width. Section gaps are exactly 64 / 96 / 128 / 128 / 128, and heading to content is 32 / 40 / 48. Radii are 6 / 7 / 10 / 16 / pill, plus 4px on link and accordion focus outlines and the 1px cap on the tracker line. Type is the kit's roles (13 label, 14 small, 15 link-list, 16 body) |
| 5 | No tells | 2 | 2 | Scanner: 0 findings (P0 0, P1 0, P2 0). The two `C2` ignores are on the one real primary. No visual tells |
| 6 | Truthful copy | **1** | **1** | "the full price, HustleXP platform fee included" (trust band) against "Quote before tax… final amount is confirmed at checkout" (step 2 quote). It's a deck string, so 2 is defensible on the letter of the anchor; the page contradicts itself, so I took 1. Everything else is deck copy or verified product strings |
| 7 | Real imagery | 2 | 2 | Approved assets only. The phone crop holds the cleaner's face and hands; the subject is visible at every width |
| 8 | Product as illustration | 2 | 2 | v3 request card in the hero; v3 intake, quote and proof in how it works |
| 9 | Accessibility | 2 | 2 | All text passes on rendered pixels at all five widths. The minimums are 5.7:1 (white on `#7C3AED`) and 6.9:1 (placeholder); hero text over the photo is at least 9.7:1. 0 targets under 44px, a 2px `#B69CFF` ring on every stop (on the composer box for the textarea) and a skip link. Under reduced motion: 0 animations, 0 video elements, the finished lit card |
| 10 | Mobile first screen | 2 | n/a | At 390×844: headline 89–183, composer 269–469 with the area line inside it (358–400), button 412–460, fine print 481, lit card 583–733. No band over 64px |
| 11 | Motion | 2 | 2 | One hero moment, played once. Measured from navigation: fonts ready at 0.12–0.15 s, typing starts at 0.37 s, values at 1.69 s, lit at 2.33–2.36 s. Steps are 320ms on `cubic-bezier(0.2,0,0,1)`, the edge 200ms, feedback 120ms. A click, focus or keystroke stops it at once. Only the two muted videos loop, and only on screen |
| | **Total** | **21/22** | **20/22** | **Page: 20/22, 9.1/10** (lower score per check). Clears the ship bar; no 0 anywhere |

**Reference test by section (390 / 1440):**

| Section | Score | Note against its two best references |
|---|---|---|
| Hero | 2 / 2 | One framed unit, calmer than Thumbtack and answered on the same screen, which Uber isn't. Polish items: the seam, the cleaner's back on the frame edge, the leftmost pendant cut by the frame top, and two small lines at 14 and 15px stacked 16px apart (fixes 5 and 9) |
| Trust band | 2 / 2 | Three equal promises, as at Wise and Opendoor. At 1440 the first column runs three lines and the others two. Fix 3 evens that out |
| Services | 2 / 2 | The kit. Uber's 3×2 grid on phones |
| How it works | 2 / **1** | Phone: a Mercury-style accordion with the quote open, 785px. Desktop: see check 1 |
| The work | 2 / 2 | Square's framed band; the pill sits top-left on the house, not on the people |
| For businesses | 2 / 2 | One quiet band, one secondary button, text on the 169 inner edge |
| FAQ | 2 / 2 | Ramp: a plain heading, all rows closed, the list on the 528 column line |
| Footer | 2 / 2 | Linear's restraint, the night strip at 4:1 (3:1 on phones), the brand on 169 and the columns on 528 and 936 |

**Measured:**
- **Left edges at 1440:**
  - 120 for section headings;
  - 145 for tile titles (kit padding);
  - 169 for everything inside a frame (hero, band, business band, footer).
- **Shared column lines at 1440:** 528 and 936 are used by the band, tiles, steps, FAQ list and footer nav. This is the single biggest polish gain since round 1.
- **Keyboard order:** skip link, brand, How it works, For businesses, Sign in, Post a task, composer, Describe your task, 6 tiles, 6 chips, (step headers on phones), Try the demo, Play video, Register your business, 5 FAQ rows, Play video, footer brand, 7 footer links, Privacy, Terms. It matches the reading order. The product crops are `inert`, so "Price details" isn't a dead tab stop.
- **Page heights:** 4,874 at 390, 5,856 at 768, 5,626 at 1024, 4,887 at 1280 and 4,929 at 1440.

## Side by side
Hero at 1440 with Uber and Thumbtack, the trust band with Wise and Opendoor, and the phone first screen with Uber, Thumbtack, Opendoor and Wise:
![[r2-compare-hero.webp]]
The column now reads as one stack on one edge, and the band is a calm three-up. A senior designer at Stripe or Linear would still change four things:
- **The photo seam at 1280+.** The photo starts at x 277 (1440). Left of it is canvas `(7,6,11)`; right of it, the photo's black is `(0–3,6–7,9–10)`. That's a straight, hard edge from the frame's top to the band, up to 7 levels apart in red. The page notes say "within 3 levels". The edge is invisible on most screens but findable on a bright OLED, and hard straight seams are exactly what reviewers find.
- **The subject on the edges at 1440.** The cleaner's back meets the frame's right edge, and the leftmost pendant shade is cut by the frame's top. Both are tangents.
- **Two small lines in two sizes.** "Nothing is booked until you approve it." (14px) and the caption (15px) sit 16px apart in the same colour, so they read as one paragraph set inconsistently.
- **The band's first column.** It runs three lines at 1440 against two in the other columns, because its sentence is 19 words long.

Other sections against their two best references, desktop then phone (Uber and Thumbtack services; Mercury and Ramp how it works; Square and Apple media; DoorDash and Square business; Ramp and Stripe FAQ; Linear and Moov footer):
![[r2-compare-sections.webp]]
Below the hero, only How it works on desktop looks less finished than its references (check 1). The rest holds up: it's as quiet as Linear and Ramp, and nothing is louder than its reference.

The strike at 1440 and 390: 0, 0.8, 1.6 and 2.5 s, finished, a click at 0.8 s, own words typed, and the field cleared:
![[r2-strike.webp]]
- The example types into the placeholder, so it's always placeholder grey and is never submitted.
- The card keeps its height in every state, so nothing below it moves.
- A click at 0.8 s jumps straight to the finished lit card. Own words return the card to its labels with empty hairline values, unlit. Clearing the field brings the lit example back.
- The waiting card's hairlines look a little like input fields. Someone might try to click into them (fix 10).

## Round 1 fix list: what landed
| # | Fix | Status |
|---|---|---|
| 1 | Caption "HustleXP turns what you write into a clear request a local business can quote."; nothing inside the card; empty, unlit waiting state | **Landed** (the deck now carries the line, and the second "clear" is approved) |
| 2 | Three-column band; area line in the composer bar; "Nothing is booked…" under the composer; drop it from the trust line | **Landed** at every width |
| 3 | One inner inset for framed cards (48 at 1024+) | **Landed.** Text sits on 120 and 169 only, plus the tiles' 145 |
| 4 | Phone hero left-aligned | **Landed** |
| 5 | Hero photo at 1024–1440 | **Partly.** The designer chose a 156px inset at 1280+ instead of `object-position: 100%`, and I agree (open point a). At 1024 the counter tip still lands at the end of the caption's lines |
| 6 | "Scope, time and price" said once above the FAQ | **Open.** It's now in trust 1 and step 2 (open point b) |
| 7 | Empty submit focuses the field | **Landed** (button and Enter). `name` is still missing: a filled submit goes to `/get-help?` and drops what the visitor typed (Martin's carry-over decision) |
| 8 | The work's play pill top-left | **Landed** |
| 9 | FAQ rows all closed | **Landed** |
| 10 | Strike starts at min(fonts, 600ms) | **Landed.** Lit at 2.36 s worst case here |
| 11 | Dusk bookshelf photo | **Open** (asset; Sebastian) |
| 12 | Curly apostrophes, "neighbor", footer columns from the grid | **Landed.** One straight apostrophe is left in an `aria-label` (step 3) |

## Copy read-through
Diagnosis (copywriting skill): **B, a real voice is present.** The deck's voice is plain, local and declarative ("the way you'd text a neighbor", "Follow it to done"). The job is to stop the page repeating itself, not to restyle it.

The AI-tell search finds nothing:
- no contrast reveals, negation lists, em dashes, self-answered questions, stock openers or exclamation marks;
- every colon is a label or a list;
- the only sentence over 20 words is FAQ 1, which is a list.

[[Voice in UI]] passes: buttons name outcomes, and "HustleXP platform fee" is used, never "payout".

**What a visitor reads on the first screen, in order:**
1. "Review a local business's quote before choosing and paying." (lead)
2. "Nothing is booked until you approve it." (under the composer)
3. "…before you choose." (trust 1)
4. "Pay after you approve. You pay at checkout, only once you've approved the quote." (trust 3)

That's one idea (you approve before you commit) four times in about 600px, plus "quote" five times. The band's third promise adds nothing the lead and fine print haven't already said. Meanwhile the one claim no competitor makes, "HustleXP reviews each quote before you see it", sits as the second half of a sentence under the vague title "Checked businesses".

**Said more than once:**
1. **Approve before you pay or book:** lead, fine print, trust 1, trust 3, FAQ 2, FAQ 5. The FAQ repeats are fine because people look them up. Trust 3 is the one to rethink (fix 3).
2. **"The scope, the time and the … price"** (trust 1) and **"the scope, time and price"** (step 2), with "before you choose" / "You choose." These are the same triad and the same verb, one screen apart (open point b).
3. **The area line** appears in the composer, under the Services heading and in the footer. It's now about 850px apart at 1440 rather than 320, so it no longer stutters, but the Services one is the weakest of the three (open point d).
4. **Three names for one destination:** "Post a task", "Describe your task" and "Get a task done" (open point c).

**Can't be proven, or contradicts the page:**
- **"the full price"** (trust 1). The quote shows the price before tax; tax is confirmed at checkout. This is check 6. The closest supportable line is the same sentence minus words: "Each quote shows the price, HustleXP platform fee included, before you choose." To keep "full price", the unlock is that quotes show sales tax before the customer chooses.

**A competitor could write it:**
- "Your to-do list, handled." Locked; the strike makes it ours.
- "Checked businesses." Vague; the line under it is the specific part.
- "Real jobs, done by local businesses." over generated footage. This is Sebastian's documented override, so it isn't scored, but it's still the line a skeptic would challenge first.

**NEW COPY on the page:** none. Every visible string is in the deck or comes from the v3 product states. "What you can count on" is an `aria-label` only.

## Gate A: logo swap
I replaced the mark with a grey ring-and-square, and "HustleXP" and "HUSTLR LLC" with "Northfield", in a copy served from memory (`swap-*.png`). **It passes over the whole page and stays weak on the static first screen, as in round 1.** The finished first screen is a dusk kitchen in a rounded frame with a composer and a three-promise strip. With "Northfield" in the nav, that still reads as a well-made home-services site. What remains HustleXP is behavioural and tonal:
- **The behaviour.** The example types itself in grey, and the card fills and lights lavender only when the request is ready. It goes dark the moment the visitor writes their own words, so lavender visibly means "lit". There's exactly one violet action on every screen.
- **The arc.** Blue-hour dusk at the top and the mark's deep violet in the night sky at the close.
- **The mirror.** The bookshelf runs from the hero card through the quote to the proof photo.

A screenshot carries only the 1px lavender edge and the violet button. The commissioned dusk bookshelf photo is still what would make the still frame unmistakable.

## Conversion on a phone
**Zero scrolls and one tap to the first keystroke.** The field is fully visible at 269–469px on the 390×844 screen. A visitor reads the headline and lead (about 3 s) and taps at about 3–4 s. The card lights at 2.3 s, so most visitors see the answer before they tap. A tap during the demo finishes it rather than fighting it.

What might make a visitor hesitate:
1. **Their words don't travel.** The textarea has no `name`, so a typed task submits to `/get-help?` empty and they type it twice. This is the largest conversion risk on the page. It's Martin's call, but the build should not ship without it.
2. **Their own words empty the card.** The demo implied a live card. Typing turns it into blank hairlines while the caption still says "HustleXP turns what you write into a clear request". It's honest (that happens after submit), but it can read as "not understood".
3. **The button label after typing.** "Describe your task" is odd once they've described it. Worth an A/B against "Get a quote" (on the deck's use list).
4. **Nothing says whether an account is needed** before intake. [NEED: the fact from Martin, then one FAQ line or fine print.]
5. **An empty tap does nothing visible.** The cursor lands in the field and the grey example stays. That's fine, but a first-time visitor may tap twice.

## The designer's open points
**(a) Hero photo inset at 1280+ vs the counter at 1024.** Keep the 156px inset at 1280 and up. The designer was right to reject round 1's fix 5: I tried `object-position: 100%` at 1440 (`photo-try-*.png`).
- The counter tip then runs behind the composer and caption.
- The blue window becomes the brightest field beside the headline.

At 1024, every alternative I tried (inset 96 at 20%, inset 64 at 35%, inset 156 at 0%) cuts the cleaner's face, so accept the counter tangent there until the bookshelf asset arrives. Two polish steps at 1280+:
- Close the seam by filling the inset strip with the photo's own black or extending the source image, so there's no hard edge. Don't use a gradient.
- At 1440 only, try a slightly smaller inset (about 120) with `object-position` near 8%, so her back clears the frame by at least 24px. Check that the counter still ends at least 24px right of the column.

**(b) "Scope, time and price" in trust 1 and step 2.** Keep it in step 2, where the quote card shows it. Cut it from trust 1: "Each quote shows the price, HustleXP platform fee included, before you choose." This deletes words without adding any. It fixes the check 6 contradiction and the triad repeat, and evens out the band's line count at 1440. It needs Sebastian's OK on the deck.

**(c) One destination, three labels.** Use two:
- The hero keeps "Describe your task", since it acts on the field it's attached to.
- The nav and footer say "Get a quote". It's on the deck's use list, matches the tile action and leads to the same place.

Drop "Post a task" (it's Airtasker's exact CTA and reads as gig language) and "Get a task done".

**(d) The area line three times.** Keep it in the composer (rule 2: place next to the action) and the footer. Drop it from under the Services heading. That's a deck edit, low priority, and no longer a stutter now that the copies are 850px apart.

**(e) Only the band's titles above the fold at 1440×900.** Keep the band where it is; don't trade hero space for it. But 1440×900 is a display, not a viewport. Chrome on a 1440×900 laptop shows about 790px. At that height the band is entirely below the fold, and the lit card's bottom (799) is cut by about 9px. Spend the effort on keeping the defining moment whole (fix 4), not on the band.

## Must fix before approval
1. **Trust band, all widths (check 6, +1 at both widths).** Sebastian changes the deck line to "Each quote shows the price, HustleXP platform fee included, before you choose." (deletion only), and the page follows.
2. **How it works, 1280 and up (check 1, +1 at 1440).**
   - Put step 1's state in the same `ps-card` frame as steps 2 and 3: the bubble, the assistant line and the request card inside one intake panel.
   - Stretch all three cards to the subgrid row (`align-self: stretch`), so the tops and bottoms match.
   - Align the bubble's left edge inside the card padding rather than 58px in from the column.

With these two, the page scores 22/22.

## Fix list for round 3 (most score-moving first)
1. **Trust band, all widths:** the "full price" deck edit above (check 6).
2. **How it works, 1280+:** frame step 1 and equalise the cards (check 1).
3. **Trust band, all widths (copy, Sebastian).** Stop the band repeating the lead. Option: titles "See the price first" / "Insured businesses" / "Every quote reviewed". The lines would be "…proof of insurance." and "HustleXP reviews each quote before you see it.", and "Pay after you approve" would drop, since the lead, the fine print and FAQ 5 already say it. These are new titles and need Sebastian's OK. This puts the one claim no competitor makes in a title.
4. **Hero, 1440×790 real viewport.** Find 16px so the lit card ends above about 780. Either keep the caption to one line at 1280+ (it needs about 560px), or set `.hero-ask` to 24 and `.hero-out` to 8. Re-measure the counter against the column after the change.
5. **Hero photo, 1280+.**
   - Remove the hard seam at the inset: fill it with the photo's own black or extend the source.
   - At 1440, give the cleaner's back at least 24px of air (inset about 120, position about 8%).
   - The pendant cut by the frame top stays until the new asset.
6. **Labels, all widths:** nav "Post a task" and footer "Get a task done" both become "Get a quote" (open point c).
7. **Composer `name`, all widths (Martin).** Carry the typed task to `/get-help`. Not a score item, but the largest conversion risk.
8. **Services subheading:** drop the third area line (deck edit, low priority).
9. **Hero small text, all widths.** Set "Nothing is booked until you approve it." and the caption in one size (both 14, or both 15). Alternatively, raise the caption's top margin to 24 so they read as two separate things.
10. **Waiting card, all widths.** Drop the title hairline, or all hairlines, so the empty card doesn't look like fields to fill in. The labels alone say it's waiting.
11. **Asset (Sebastian).** The dusk bookshelf-assembly photo as specified in round 1. It's the fix for the 1024 tangent, the cut pendant and Gate A's still frame.
12. **Small things:**
    - Curly apostrophe in the step 3 `aria-label`.
    - The hero CSS comment claims the comma line break at every width; 768 sets the headline on one line, which looks good, so fix the comment, not the page.

Related: [[Round-1-Review]] · [[Round-0-Review]] · [[Landing Page]] · [[Quality Scorecard]] · [[Brand from the Mark]] · [[Landing References]] · [[Landing Copy Deck]]
