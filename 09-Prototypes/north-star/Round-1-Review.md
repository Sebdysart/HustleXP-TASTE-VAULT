---
tags: [hustlexp, design, prototype, landing, review]
---
# North star, round 1: independent review

Reviewed 2026-11-24. The page is `09-Prototypes/north-star/r1/index.html`. It was checked against [[Quality Scorecard]], [[Brand from the Mark]], [[Voice in UI]], [[AI Slop Tells]], [[Landing Page]], [[Landing Copy Deck]], [[Landing References]] and [[Round-0-Review|the round 0 fix list]].

I captured everything myself with Python Playwright and Chrome, serving the vault through request routing:
- widths 390×844 (2x), 768, 1024, 1280 and 1440×900, as full pages and first screens;
- the strike at 0, 0.8, 1.6 and 2.5 s, and finished;
- a click into the composer at 0.8 s, a custom task typed, and the field cleared again;
- every width under `prefers-reduced-motion`;
- a logo-swap copy.

Captures, scripts and measurements are outside the vault in `/home/claude/north-star/review-r1/`. I didn't use the designer's measurement output.

## Verdict
**The page ships, and it's the best landing page this project has produced, but it isn't a 10 yet. My score is 9.1 (20/22), not the self-scored 22/22.** Every fix from round 0 that the designer could make has landed:
- one framed hero with the strike inside it;
- the trust band attached to the frame;
- how it works as an accordion on phones (785px, down from 2,211) and unframed columns on desktop;
- the footer fixes;
- the example typed in placeholder colour;
- a strike that lights about 2.3 s after the fonts load.

Two things keep it off 22, and they share one cause: the hero says things twice.
- **Check 6 (copy), 1 on phone and desktop.** "Here's the work in your request." captions a request the visitor didn't write. It's the honesty problem round 0 fixed in the composer, moved into the caption. It also repeats step 1's line word for word.
- **Check 1 (reference test), 1 on desktop, in the trust band.**
  - The area line is styled as a fourth "promise" (bold label with a colon) beside the three real ones. That makes a 4-up where Wise and Opendoor use three, and a 2×2 at 1024.
  - The band's first promise repeats "Nothing is booked until you approve it." about 400px below the same line in the composer.

Both fixes are small. Ranked fix list items 1 and 2 would make it 22/22. Items 3 to 6 are what a senior designer would still change after that.

## Scores
Each check is scored per section at 390 and 1440, using the anchors. Where two scores were defensible, I took the lower one and say why.

| # | Check | 390 | 1440 | Lowest section and why |
|---|---|---|---|---|
| 1 | Reference test | 2 | **1** | Trust band at 1440 (and 1024). The area line is set as a fourth promise ("Serving the Eastside:" as a bold title), so the band reads as 4 unequal items, not Wise's 3. The first promise repeats the composer's fine print on the same screen. Every other section is 2 at both widths (table below) |
| 2 | Hierarchy | 2 | 2 | Headline, then the composer and its one violet button, then the lit card. At 1440 the three blown-out pendant lamps are the brightest pixels in the frame. They're above the headline's right edge, not on it, so the headline still leads |
| 3 | Violet discipline | 2 | 2 | 1 violet fill per screen at every scroll position (measured in half-screen steps). Lavender appears only on the ready card's edge, "Price details", "Try the demo" and focus rings |
| 4 | System fidelity | 2 | 2 | Computed styles: every gap and padding is on the 4…128 scale. Section gaps are exactly 64 / 96 / 128 / 128 / 128 at 390 / 768 / 1024 / 1280 / 1440. Radii are 6/7/10/16/pill, plus a 1px cap on the 2px tracker line (kit crop). Nothing is under 13px. See the optical note in fix 3 |
| 5 | No tells | 2 | 2 | Scanner: 0 findings (P0 0, P1 0, P2 0). The two `C2` ignores are on the one real primary. No visual tells |
| 6 | Truthful copy | **1** | **1** | "Here's the work in your request." sits over an example the visitor didn't type. It's a real product string, but used here it tells the visitor the example is theirs. Everything else is deck copy, verified UI strings, or the round-0-approved waiting line |
| 7 | Real imagery | 2 | 2 | Approved assets only. The phone crop holds the cleaner's face and hands, and the subject is visible at every width |
| 8 | Product as illustration | 2 | 2 | The v3 request card in the hero, and v3 intake, quote and proof in how it works |
| 9 | Accessibility | 2 | 2 | All text passes on rendered pixels at all five widths. The lowest are 5.7:1 (white on `#7C3AED`) and the placeholder at 6.9:1. Over the photo, every hero text reads above 8.6:1. There are 0 targets under 44px, every focus stop has a 2px `#B69CFF` ring (the composer shows it on the box), and there's a skip link. Under reduced motion: 0 animations, no video elements, the finished lit card |
| 10 | Mobile first screen | 2 | n/a | Composer top 269px, button 412–460, area line 358–400 (inside the composer), lit card 560–710. No band over 64px |
| 11 | Motion | 2 | 2 | One hero moment, played once. Lit at 2.4 s after navigation (2.3 s after fonts). Steps are 320ms on `cubic-bezier(0.2,0,0,1)`, the edge 200ms, feedback 120ms. Clicking, focusing or typing stops it at once. Only the two muted videos loop, and only on screen |
| | **Total** | **21/22** | **20/22** | **Page: 20/22, 9.1/10** (the lower score per check). Clears the ship bar; no 0 anywhere |

**Reference test by section (390 / 1440):**

| Section | Score | Note against its two best references |
|---|---|---|
| Hero | 2 / 2 | At 1440 it's one calm framed unit, calmer than Thumbtack without the stats row. It's busier than Uber, because the caption and the card add two blocks under the input, but those two blocks are the defining moment. At 390 it's form-first like Uber, and the card answers the composer before any scroll |
| Trust band | 2 / **1** | Phone: three stacked promises under the photo crop, fine. Desktop: see check 1. Opendoor and Wise show three equal items. Ours shows four, and the first one is an address |
| Services | 2 / 2 | The kit. The 3×2 phone grid matches Uber |
| How it works | 2 / 2 | 1440: B's unframed columns. The three states start on one line (y 1990), there are no nested frames, and it's lighter than Mercury. 390: an accordion like Mercury's phone version. Steps 785px, section 985px (was 2,211) |
| The work | 2 / 2 | Square's framed band. At 390 the play pill sits on the woman's hands and mug (fix 8) |
| For businesses | 2 / 2 | One quiet band, one secondary button |
| FAQ | 2 / 2 | Ramp's structure. The first row is open by default; Ramp's are all closed (fix 9) |
| Footer | 2 / 2 | The Support duplicate is gone, links are 44px, and the play pill sits on sky at 3:1. Thinner than Linear (two link columns), but honest |

**Measured:**
- **Violet and lavender:** at 390 and 1440, one violet fill on the first two half-screens, then none. Lavender appears on the lit card edge (hero only), "Price details" (how it works) and "Try the demo".
- **Keyboard order:** skip link, brand, (nav), Sign in, (Post a task), composer, Describe your task, 6 tiles, 6 chips, steps (accordion headers on phones; Up/Down/Home/End work), Try the demo, Play video, FAQ, footer. It matches the reading order.
- **Page heights:** 5,049 at 390, 5,946 at 768, 5,718 at 1024, 4,934 at 1280 and 4,976 at 1440.

## Side by side
Hero at 1440 with Uber and Thumbtack, and the phone hero with Uber, Thumbtack and Opendoor's strip:
![[r1-compare-hero.webp]]
The frame fixed round 0's main problem: it now reads as one unit. It's the only hero in the set where the input is answered on the same screen. Three things a senior designer would still change:
- **The composer's fine print at 1024 and up.** It wraps to two 14px lines ("Nothing is booked / until you approve it.") squeezed beside the button. It looks like an afterthought next to Thumbtack's single line under the field.
- **The counter tangent at 1024–1440.** The photo's lit counter edge ends exactly in the gap between the composer and the card, pointing at the caption (at 1024 it passes behind the card's top-right corner).
- **Mixed alignment on the phone.** The headline and lead are centred over a left-aligned composer, caption and card. Uber and Thumbtack phones run one left edge.

Other sections against their two best references, desktop then phone (Uber and Thumbtack services; Ramp and Mercury how it works; Square and Apple media; DoorDash and Square business; Ramp and Stripe FAQ; Linear and Moov footer):
![[r1-compare-sections.webp]]
Below the hero, nothing looks cheaper or busier than the references. What separates it from Linear or Stripe polish is optical: at 1440 the page has five left text edges (120 section headings, 145 tiles, 153 business band, 161 footer, 169 hero and band) because each framed card has its own inset (48, 32, 40). See fix 3.

The strike at 1440 and 390: 0, 0.8, 1.6 and 2.5 s, finished, a click at 0.8 s, and own text typed:
![[r1-strike.webp]]
- The example types into the placeholder, so the field stays empty and the example is always placeholder grey (6.9:1, clearly dimmer than typed ink).
- The card never changes height, so nothing below it moves.
- A click at 0.8 s jumps to the finished lit card.
- Own text turns the card dark with its waiting line. Clearing the field brings the lit example back.
- At 0 s the composer is blank for 240ms plus the font wait. On a slow connection, `document.fonts.ready` can push the lit moment well past 3 s (fix 10).

## Round 0 fix list: what landed
| # | Fix | Status |
|---|---|---|
| 1 | One framed hero at 1024+; no empty band above the headline | **Landed.** The headline starts 48px inside the frame; the band is attached at the frame's bottom |
| 2 | Accordion on phones; unframed columns at 1280+ | **Landed.** 785px of steps at 390 (was 2,211); no nested step frames at 1280/1440 |
| 3 | Footer: merge Support, crop the phone strip to 3:1 | **Landed.** Company: About, Blog, Support, Contact; 3:1 at 390 with the control on sky |
| 4 | Footer links at least 44px wide | **Landed.** 0 targets under 44 at any width |
| 5a | Example in placeholder colour | **Landed**, and better than asked: it's typed into the placeholder, never into the value |
| 5b | `name` on the textarea | **Open** (waits on Martin's carry-over decision). An empty submit still goes to /get-help with nothing |
| 5c | Strike about 2.5 s | **Landed.** Lit at 2.3 s after fonts |
| 6 | Trust widows at 1440 | **Landed.** No one-word lines |
| 7 | C's phone crop | **Landed** |
| 8 | Second "clear" | **Open** (needs Sebastian). Still used once (step 1) |
| 9 | Dusk bookshelf photo | **Open** (asset gap) |

## Copy read-through
I read the page top to bottom as a visitor. For the copywriting skill's three-question gate, the deck's voice and [[Voice in UI]], it passes on tone: plain, specific and confident, with no exclamation marks. The copywriting skill's AI-tell search finds no contrast reveals, negation lists, em dashes, colon reveals or stock openers; the colons are labels and lists. The problem is repetition. The hero and the band spend the visitor's attention saying the same things twice.

**Said more than once:**
1. **"Nothing is booked until you approve it."** appears 3 times. It's under the composer at every width, again in the trust band's first promise (on the 1440 first screen they're about 400px apart), and again in FAQ 2. The FAQ repeat is fine, since FAQs are looked up. The band repeat isn't. Keep it under the action (references rule 3) and ask Sebastian to drop it from the trust line.
2. **"Here's the work in your request."** appears in the hero caption and word for word in step 1's intake line. On desktop both are visible on the same scroll.
3. **"A local business sends the scope, time and price."** (trust band) and **"A local business quotes the scope, time and price."** (step 2) are the same sentence and the same triad, one screen apart.
4. **The service-area line** appears 3 times per width: hero or band, the services subheading, and the footer. The deck asks for this. At 1440 the band and the services subheading are only about 320px apart, so it reads as a stutter there.
5. **Paying at checkout** comes up 3 times: trust 3, FAQ 5, and the business line. That's acceptable; each is said to a different reader.

**Vague, or a line a competitor could write:**
- "Your to-do list, handled." could run on TaskRabbit or Angi. It's locked, and the strike under it is what makes it ours. That's fine as long as the strike stays.
- "Checked businesses" is a vague title, but its line is specific (insurance proof, each quote reviewed).
- "Real jobs, done by local businesses." could be any marketplace's line, over generated footage. This is Sebastian's documented override, so it isn't scored, but it's the line most likely to be challenged.

**Underplayed:** "HustleXP reviews each quote before you see it" is the one claim no competitor makes. It appears once, as 16px muted body text in the band's third column. Consider letting it carry its column's title (new copy, Sebastian).

**Small things:**
- Apostrophes are mixed: "Here’s" is curly; "business's", "you'd", "you've", "don't" and "it's" are straight. Pick one style.
- "neighbour" is British spelling on a Washington product (it's in the deck too).
- The button still says "Describe your task" after the visitor has described it. It's a deck string, but it's worth an A/B idea against "Get a quote", which is on the deck's use list.

**NEW COPY on the page:**
- "Here's the work in your request." A trimmed product string. **Not acceptable in this position** (check 6).
- "HustleXP turns what you write into a request a local business can quote." Approved in round 0. Good.
- "What you can count on" (aria-label only). Fine.

## Gate A: logo swap
I swapped the mark for a grey ring-and-square, and "HustleXP" and "HUSTLR LLC" for "Northfield" everywhere in a copy outside the vault, then looked at 390 and 1440 (`swap-*.png`). **It mostly passes, a little more weakly than round 0's A on the static first screen, and more strongly over the whole page.** The finished first screen is a dusk photo frame with a composer and a three-promise strip, which is Thumbtack's and Opendoor's pattern. With "Northfield" in the nav, the still frame reads as a well-made home-services site. What stays HustleXP:
- **Behaviour:** the card fills from the typed sentence, and its edge lights lavender only when it's ready. It goes dark the moment you type your own words, so lavender visibly means "ready". Violet does one job on every screen.
- **The arc:** blue-hour dusk at the top and the mark's deep violet in the night sky at the close. That arc is now complete at both ends, which round 0's A lacked.
- **The mirror:** the bookshelf runs from the hero card to the proof photo, though the hero photo shows a cleaner, not that bookshelf.

The brand lives in the motion and the lit edge, and a screenshot of the finished state shows only a 1px lavender border. The asset gap (fix 11) is what would make the still frame unmistakable.

## Conversion on a phone
**Zero scrolls and one tap to the first keystroke.** The field is fully visible at 269–469px. A typical visitor reads the headline and lead (about 3 s) and taps at about 4 s. The card lights at 2.3 s, so most visitors see the answer before they tap, and a tap during the demo finishes it instantly instead of fighting it.

What might make a visitor hesitate:
1. **The example sits in the field** in a fairly bright placeholder (6.9:1). Some visitors will press "Describe your task" without typing, thinking the example will be sent. The textarea has no `name` and no empty-state handling, so they land on /get-help with nothing. An empty submit should focus the field instead (fix 7).
2. **Typing their own words turns the lit card dark.** The demo implied a live card, and the visitor's own words don't build one. That's honest, but it can read as "not understood". After fix 1, the waiting state should look like an empty request card, not a grey sentence.
3. **The area line sits between the field and the button,** two lines with five city names. It's useful (people outside the area learn it here), but it's more reading at the moment of action.
4. **Nothing says whether an account is needed** before intake. [NEED: the fact from Martin, then one FAQ line or fine print.]

## The designer's open questions
- **Trust band about 70px below the fold at 1440×900:** keep it. Measured: the band runs from 804 to 969. Its titles and first lines show above the fold and the bottom 69px is below, which works as a scroll cue (Opendoor's strip also sits at the image's bottom edge). Pulling it fully above the fold would mean cutting about 70px from a 706px stage that already holds headline, lead, composer, caption and card; don't trade the strike for it. Fix 2 removes the band's fourth column, so the three titles read as one row in that 96px peek.
- **Accordion default on phones, step 2 or 1:** keep step 2. The hero already shows step 1's card a screen earlier. The quote is the bolt's crossbar and the only place on the phone page that shows a price and the platform fee working (Wise's proof-by-demonstration). Closing step 1 also hides the repeated "Here's the work…" line on phones. The closed rows' dim `#B5AFBD` titles read a little "disabled"; that's acceptable, and Mercury does the same.
- **"Here's the work in your request." under an example:** replace it (fix 1). Use the round-0-approved sentence as the permanent caption above the card: "HustleXP turns what you write into a request a local business can quote." It's true before and after the visitor types, and it isn't a repeat of step 1. The card's waiting state then shows the card's own labels (Job details, Item, Room) with empty values, unlit, so there's no new copy and no grey paragraph in a box.
- **A second "clear":** in that same caption, "…into a clear request a local business can quote." It sits on the one element that literally becomes clear and lights up, and it mirrors step 1's "a clear request". Don't put it in the headline or the trust titles. This is new copy and needs Sebastian's OK.
- **The asset gap:** commission a dusk photo of a business assembling a flat-pack bookshelf in a living room. It should have:
  - a dark left third for the column;
  - an upper-left key light (brand rule 4; today's photo is lit by overhead pendants and a window on the right);
  - shadows at hue 250–265 with the warm window light only as an accent;
  - no logos.

  It closes the bolt's mirror (the same shelf in the hero and the proof), matches the card's "Living room", and would remove the counter tangent. Until then, keep the cleaner. Don't promote the proof photo into the hero: it's a phone snapshot, and it would make the ending visible at the start.

## Fix list for round 2 (most score-moving first)
1. **Hero caption, all widths (check 6, +1 at both widths).** Replace "Here's the work in your request." with "HustleXP turns what you write into a request a local business can quote." (approved). If Sebastian agrees, make it "a clear request". Remove the sentence from inside the card. The waiting state shows the card's labels with empty values, unlit.
2. **Trust band at 1024 and up (check 1, +1 at 1440).**
   - Make it three promises in three columns (Wise and Opendoor). Remove the `.band-area` column.
   - Mirror the phone order in the hero column: the area line goes in the composer bar (stack the bar, line over button, if it wraps to three lines at 480px), and "Nothing is booked until you approve it." goes one line under the composer. That also fixes the two-line fine print beside the button.
   - Ask Sebastian to drop the second sentence of the trust line "See the price first" (deck edit, no new words), so the first screen says it once.

   Items 1 and 2 together make the page 22/22.
3. **Optical left edges at 1440 (polish, check 1 margin).** Give framed cards one inner inset. Set `.biz-band` padding 32 → 48 and `.foot-body` inline padding 40 → 48 at 1024 and up, to match the hero stage, so text sits on 120 (page) and 169 (inside frames) only. Tiles keep 24; they're a grid, not a frame.
4. **Phone hero, 390 to 767 (check 1 margin).** Left-align the headline and lead (`.hero-copy` justify-items start, text-align left, as at 768). Then headline, lead, composer, caption and card share one left edge, as in Uber's and Thumbtack's phone heroes.
5. **Hero photo, 1024–1440.** The lit counter edge ends in the gap between the composer and the card. Try `object-position: 100% 50%` (about 67px of slack at 1440) or crop the source so the counter starts right of the column plus 48. The bookshelf photo (fix 11) should be composed for this.
6. **The repeated triad (copy, Sebastian).** The trust line and step 2's line are the same sentence. After fix 2, change step 2's line or the trust line so "scope, time and price" appears once above the FAQ.
7. **Empty submit (conversion, all widths).** If the textarea is empty, "Describe your task" and Enter should focus the field rather than navigate. Add `name` once Martin decides carry-over.
8. **The work, 390.** Move the play pill top-left (as in the footer strip) so it doesn't sit on the subject's hands.
9. **FAQ, all widths.** Start all rows closed, as Ramp does. The open first answer repeats the services list a screen later.
10. **Strike start.** Start at `min(fonts.ready, ~600ms)` instead of waiting indefinitely, so a slow font load can't push the lit moment past 3 s. Keep the 2.3 s sequence.
11. **Asset (Sebastian):** a dusk bookshelf-assembly photo, as specified above.
12. **Small things:**
    - Use one apostrophe style throughout.
    - Raise "neighbour" → "neighbor" with Sebastian (deck).
    - At 1280 and up the footer columns are fixed pixels (343 / 384); derive them from the 12-column grid when building.

Related: [[Round-0-Review]] · [[Landing Page]] · [[Quality Scorecard]] · [[Brand from the Mark]] · [[Landing References]] · [[Landing Copy Deck]]
