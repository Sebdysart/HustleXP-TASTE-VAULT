---
tags: [hustlexp, design, prototype, landing, review]
---
# North star, round 3: independent review

Reviewed 2026-11-24. The page is `09-Prototypes/north-star/r3/index.html`. I checked it against [[Quality Scorecard]], [[Brand from the Mark]], [[Voice in UI]], [[AI Slop Tells]], [[DESIGN]], [[Landing Page]], [[Landing Copy Deck]], [[Landing References]] and [[Round-2-Review|the round 2 fix list]].

I captured and measured everything myself (Python Playwright and Chrome, with the vault served through request routing). I didn't use the designer's measurements.
- **Widths:** 390×844 (2x), 768, 1024, 1280 and 1440×900, full pages and first screens. I also checked 320, 360, 414, 640 and 1920 for overflow.
- **The strike:**
  - captured at 0, 0.8, 1.6, 2.5 s and finished, timed from navigation;
  - timed on six loads;
  - tested with a click at 0.8 s, typed words, a cleared field, and empty and filled submits;
  - tested at every width under `prefers-reduced-motion`.
- **Contrast:** every text box, measured on the rendered pixels with the text hidden. Text over the photo is judged against its 98th-percentile background pixel.
- **Other passes:** a full Tab pass at 390 and 1440, computed spacing, radii and type, violet and lavender counted per half-screen, the scanner, video play and pause, and a logo-swap copy (served from memory, never written to the vault).

Captures, scripts and JSON are in `/home/claude/north-star/review-r3/`.

## Verdict
**Score: 10.0 on the checks (22/22), phone and desktop. This is the first round where I can't find a check below its 2 anchor.**
- Both points lost in round 2 have been won back:
  - Trust 1 no longer says "full price", so it no longer contradicts the quote card.
  - All three How-it-works states are now one card family, with matching tops and bottoms.
- The round 2 polish items landed too: the seam, the small-text sizes, the waiting-card hairlines, the 1440×790 fit, the labels, the area line and the apostrophe.

**Is it ready to be approved as the north star? Yes.** Nothing has to change before approval.

A "true 10" also needs the Gates:
- **Gate A (logo swap)** passes, as in round 2, and is still weak on the static first screen.
- **Gates B and C** (five people, blind) haven't been run. This page is the one to run them on now; the scorecard plans them for round 3.
- **Gates D and E** come after the build.

Before the build starts, two things need an owner rather than a designer:
- **Martin:** the composer's `name` and how the typed task gets to /get-help. The build must not ship without it.
- **Sebastian:** decide whether "Real jobs, done by local businesses." stays over generated footage (see the copy read-through).

Everything else is a nice-to-have. The ranked list is at the end.

## Scores
Each check is scored per section at 390 and 1440 (768, 1024 and 1280 were checked as well), against the anchors. No check had two defensible scores this time. The "closest to a 1" column names the section that would drop first, and why.

| # | Check | 390 | 1440 | Lowest section (closest to a 1) |
|---|---|---|---|---|
| 1 | Reference test | 2 | 2 | **Hero at 1440.** Next to Uber it carries seven stacked parts against Uber's five, and the cleaner's back is cut by the frame's right edge. Both are polish, not "cheaper or busier". How it works now matches Ramp: three framed cards, rows at 1998–2540. Steps 2 and 3 end about 42px above their card's bottom (nice-to-have 1) |
| 2 | Hierarchy | 2 | 2 | **Hero at 1440.** The three pendant shades are still the brightest pixels in the frame, but they sit right of the headline. Squinted, the order is headline, then the violet button, then the lit card, then the band |
| 3 | Violet discipline | 2 | 2 | **Every screen.** One violet fill (the hero button) in the first two half-screens, and none after. Lavender appears only on the lit card's edge, "Price details" (inside the inert quote crop), "Try the demo" and the focus ring |
| 4 | System fidelity | 2 | 2 | **None.** Computed styles show 0 paddings, margins or gaps off the 4…128 scale at any width. Section gaps are exactly 64 / 96 / 128 at 390 / 768 / 1024+. Heading to content is 32 / 40 / 48. Radii are 4 (focus outlines on links), 6, 7, 10, 16 (composer) and pill (chips, status, video control). Type uses the Type roles; the smallest is 13px |
| 5 | No tells | 2 | 2 | **None.** Scanner: 0 findings (P0 0, P1 0, P2 0), with two `C2` ignores, both on the one real primary. No visual tells |
| 6 | Truthful copy | 2 | 2 | **Trust 1 against the quote crop** is the closest. Trust 1 promises "the scope, the time and the price". The quote crop shows the time and the price but no scope line. That's not a contradiction (the full v3 quote card has the scope), so it's a 2, with nice-to-have 1 to show it. Every visible string is in the deck, or is a v3 product string, or is the brief's bookshelf example |
| 7 | Real imagery | 2 | 2 | **Hero at 1440.** The subject is visible at every width, though her back runs off the frame edge. Approved assets only. The montage heading is Sebastian's documented override and isn't scored, but see the copy read-through |
| 8 | Product as illustration | 2 | 2 | v3 request card in the hero; v3 intake, quote and proof in How it works |
| 9 | Accessibility | 2 | 2 | **The primary button** is the minimum: white on `#7C3AED` at 5.7:1. Placeholder 6.9:1; every other text 8.1:1 or more; hero text over the photo at least 11.8:1 (at 1024). 0 targets under 44px at 390 or 1440. Every Tab stop has a 2px `#B69CFF` ring (on the composer box for the textarea). Reduced motion: 0 animations, 0 video elements, the finished lit card |
| 10 | Mobile first screen | 2 | n/a | At 390×844 the first screen has everything:<br>• headline 89–183;<br>• composer 269–469, with the area line inside it (358–400) and the button at 412–460;<br>• fine print 481, caption 526;<br>• lit card 580–730;<br>• photo from 762.<br>The largest gap is 32px |
| 11 | Motion | 2 | 2 | One hero moment, played once. Six loads: fonts ready at 0.11–0.15 s, typing at 0.36–0.40 s, values at 1.67–2.03 s, lit at 2.31–2.35 s. Transitions are 120 / 200 / 320ms on `cubic-bezier(0.2,0,0,1)` only. A click, focus or keystroke stops the moment at once. The two muted videos play only on screen and pause when scrolled away (checked) |
| | **Total** | **22/22** | **22/22** | **Page: 22/22, 10.0/10.** Clears the ship bar; no check below 2 |

**Reference test by section (390 / 1440):**

| Section | Score | Against its two best references |
|---|---|---|
| Hero | 2 / 2 | Uber, Thumbtack. One framed unit, and it answers on the first screen. Polish: the cleaner's back on the frame edge at 1440, the pendant cut by the frame top, and the counter tip under the caption at 1024 |
| Trust band | 2 / 2 | Wise, Opendoor. Three equal promises on the 528 and 936 lines. Line counts are 3 / 2 / 2 at 1440, 4 / 2 / 2 at 1024 and 5 / 3 / 2 at 768 |
| Services | 2 / 2 | Uber, Thumbtack. The kit; a 3×2 grid on phones |
| How it works | 2 / 2 | Ramp, Mercury. Three framed cards on one row (1998–2540 at 1440), and step 1's bubble sits inside the card padding. Phone: the accordion, open on the quote |
| The work | 2 / 2 | Square, Apple. One framed band, pill top-left |
| For businesses | 2 / 2 | DoorDash, Square. One quiet band, one secondary button |
| FAQ | 2 / 2 | Ramp, Stripe. Plain heading, five closed rows on the 528 line |
| Footer | 2 / 2 | Linear, Moov. Night strip at 4:1 (3:1 on phones); brand on 169, columns on 528 and 936 |

**Measured:**
- **Alignment at 1440.** Text inside frames sits on 169. Section headings sit on 120, and tile titles on 145. The band, tiles, steps, FAQ list and footer columns share 528 and 936. At 1024 the band also sits on the tiles' 363 and 685.
- **Page heights:** 4,767 at 390, 5,974 at 768, 5,742 at 1024, 4,868 at 1280 and 4,909 at 1440. There's no horizontal overflow from 320 to 1920.
- **Keyboard order (1440):** skip link, brand, How it works, For businesses, Sign in, Describe your task (nav), composer, Describe your task, 6 tiles, 6 chips, Try the demo, Play video, Register your business, 5 FAQ rows, Play video, footer brand, 7 footer links, Privacy, Terms. On phones, the three step headers come before Try the demo. The order matches reading order, and the product crops are `inert`.
- **The seam at the photo inset is gone.** I measured the column at the inset with the hero copy hidden, down the full frame height. The largest difference is 2 levels at 1280 and 0 at 1440. The photo's own pixels 3px apart differ by up to 3.

## Side by side
Hero at 1440 with Uber and Thumbtack; the trust band with Wise and Opendoor; phone first screen and band with Uber, Thumbtack and Wise:
![[r3-compare-hero.webp]]
Next to Uber, the left column is the busiest thing on the page. It stacks seven parts: headline, lead, composer (with a two-line area line inside it), fine print, caption and card. A senior designer would leave the structure alone; the strike needs the caption and the card. They would still change three things, all small:
- **The nav button.** It sits on the same screen as the hero button, with the same label (open point a).
- **The band's HustleXP and "each quote" echoes** (open point b).
- **The photo edges.** The cleaner's back is cut by the frame's right edge at 1440, and the left pendant by the frame's top. These wait for the bookshelf photo.

Other sections against their two best references, desktop then phone:
![[r3-compare-sections.webp]]
- Below the hero, nothing looks cheaper or louder than its reference.
- How it works now reads like Ramp's card row. Only steps 2 and 3 end about 42px above their card bottoms, where step 1 fills its card.
- On phones the quote breakdown's "Separately stated sales tax / Confirmed at checkout" wraps to two lines on each side. It's the clumsiest line on the page at 390.

The strike: 1440 and 390 at 0, 0.8, 1.6 and 2.5 s, then finished; a click at 0.8 s, own words typed, the field cleared, and reduced motion:
![[r3-strike.webp]]
- The example types into the placeholder only, so it's always placeholder grey and is never submitted.
- The card keeps its height in every state (150px).
- The waiting card has no hairlines now (round 2's fix 10). Before the values arrive, it shows a 36px blank band above "Job details", because the title slot is reserved. That's honest, but it reads as a gap for about 1.7 s.
- Own words return the card to its labels, unlit. Clearing the field brings the lit example back.

## Round 2 fix list: what landed
That list carried everything still open from rounds 0 and 1.

| # | Fix | Status |
|---|---|---|
| 1 | Trust 1 without "full" (check 6) | **Landed.** The deck now reads "Each quote shows the scope, the time and the price, HustleXP platform fee included, before you choose." |
| 2 | Frame step 1 and equalise the cards at 1280+ (check 1) | **Landed.** One `ps-card` intake panel; all three cards span 1998–2540; the bubble is inside the padding |
| 3 | Band titles that stop repeating the lead | **Landed** (Sebastian): See the price first / Insured businesses / Every quote reviewed |
| 4 | Lit card whole in a 1440×790 window | **Landed.** The card ends at 771 (1440). At 1280 it ends at 757; see nice-to-have 6 |
| 5 | Photo: no seam; 24px of air behind the cleaner at 1440 | **Seam landed** (0–2 levels). **Air not adopted.** The designer kept the counter clear of the column instead (I measured 33px at 1440 and 24 at 1280). I agree; see open point d |
| 6 | One label for /get-help | **Landed as Sebastian decided:** "Describe your task" in the nav, hero and footer. This replaces my predecessor's "Get a quote" proposal |
| 7 | Composer `name` (Martin) | **Open.** A filled submit still goes to `/get-help?` with nothing in it |
| 8 | Drop the third area line | **Landed.** It's now in the composer and the footer only |
| 9 | Hero small text in one size | **Landed.** The fine print and caption are both 14px, 24px apart |
| 10 | Waiting card without hairlines | **Landed**; see the strike note on the blank title slot |
| 11 | Dusk bookshelf photo | **Open** (commissioned) |
| 12 | Step 3 apostrophe; the hero CSS comment | **Landed.** No straight apostrophes are left in copy or labels |

## Copy read-through
**Diagnosis (copywriting skill): B, a real voice is present.** The page sounds plain, local and declarative: "the way you'd text a neighbor", "Follow it to done", "Run a service business on the Eastside?". So the job is to stop repetition, not restyle anything. Read top to bottom as a visitor:

**What works.**
- The headline is the one punchy line, and the strike earns it.
- Every promise has its condition close by. "Nothing is booked until you approve it." sits under the composer. The quote's "Your final amount is confirmed at checkout, before you pay" sits under the price.
- The one claim no competitor makes now heads a column: "Every quote reviewed".
- The bookshelf story is good writing. "Assemble a bookshelf" becomes "Assemble a 6 ft bookshelf" after the follow-up question, which shows step 1's line instead of saying it.

**The AI-tell search finds nothing:**
- no contrast reveals, negation lists, em dashes, self-answered questions, stock openers or exclamation marks;
- the colons are labels ("Serving the Eastside:", "Next:");
- sentences over 20 words: only FAQ 1 (a list), and trust 1 is the longest promise at 18.

The fragment cap holds: "You choose." is the only short punch besides the headline. [[Voice in UI]] passes: buttons name outcomes, and the page uses "HustleXP platform fee" and never "payout".

**Said more than once:**
1. **"Nothing is booked until you approve it."** The brief expected it in the trust band. It isn't there any more: it appears under the composer and in FAQ 2, which is the deck's rule. The idea behind it (you approve before you commit) is still said three times on the first desktop screen: the lead ("before choosing and paying"), the fine print, and trust 1 ("before you choose"). That's down from four. Then "You choose." (step 2) and FAQs 2, 3 and 5 repeat it, which is fine for reference copy.
2. **"HustleXP" four times in about 330px** at 1440: caption, trust 1, trust 2, trust 3 (five with the nav). **"Quote" five times** on the first screen. Trust 1 says "Each quote" and trust 3 says "each quote". Trust 3's line also restates its title. See open point b.
3. **"Describe"** appears three times on the first desktop screen: nav button, lead, hero button (open point a).
4. **"Get a quote" six times** on desktop tiles. Uber repeats "Details" the same way, so it's fine; see open point e.

**Vague, or a competitor could write it:**
- "Your to-do list, handled." (locked; the strike makes it ours).
- "See the price first" and "Insured businesses" could be Thumbtack or Angi titles. Their lines are the specific part, so leave them.
- "What can we help you with?" is deliberately the intake's question.

**Can't be proven, or the page doesn't show it:**
- **Trust 1's "scope".** The quote crop shows the time and price, but the scope line from the full v3 quote card was cropped out. Adding back the v3 row "Note from the business: 'Assembly and wall anchoring, about two hours. We bring our own tools.'" makes the crossbar prove trust 1 (nice-to-have 1).
- **"Real jobs, done by local businesses."** sits over generated footage. It's Sebastian's documented override, so I didn't score it. It is still the one sentence on the page that isn't literally true, and it's the section most likely to be named in Gate B ("does any part look AI-made?"). I recommend the deck's fallback, "Yard work, painting, moving, mounting and more." If the override stays, record it as reconfirmed after Gate B.
- **The fee as a number.** The demo quote shows $6.75 on $90.00, so anyone can work out the 7.5%. The rule (never state the percentage) is kept. Sebastian should know the demo reveals it.

**NEW COPY on the page:** none, apart from the brief's bookshelf example. The placeholder ("I need a flat-pack bookshelf put together in my living room.") and the card values aren't in [[Landing Copy Deck]]. Add them, so the build session has one source (housekeeping).

## Gate A: logo swap
I replaced the mark with a grey ring-and-square, and "HustleXP" and "HUSTLR LLC" with "Northfield", in a copy served from memory (`swap-first-1440.png`, `swap-full-*.png`). **It passes over the whole page and stays weak on the static first screen, as in round 2.**

The finished first screen, with "Northfield" in the nav, is still a well-made home-services site: a dusk kitchen in a rounded frame, a composer and a three-promise strip. What remains HustleXP is behaviour and order:
- The example types itself in placeholder grey. The card fills, and lights lavender only when the request is ready, then goes dark the moment the visitor writes their own words. Lavender visibly means "lit", and there is exactly one violet action on every screen.
- The page runs from blue-hour dusk to the mark's deep violet in the footer sky.
- The bookshelf runs from the hero card through the quote to the proof photo.

A screenshot carries only the 1px lavender edge and the violet button. The commissioned dusk bookshelf photo is still the asset that would make the still frame unmistakable, because it would put the story into the hero image itself.

## Conversion on a phone
**Zero scrolls and one tap to the first keystroke.**
- The field is fully visible at 269–469 on the 390×844 screen (and still above 505 at 320×640).
- The card lights at 2.35 s. A visitor reads the headline and lead in about 3 s and taps at about 3–4 s, so most see the finished demo first.
- A tap during the demo finishes it rather than fighting it.

What might make a visitor hesitate:
1. **Their words don't travel.** The textarea has no `name`, so a filled submit lands on `/get-help?` empty, and they type it twice. This is the largest conversion risk on the page (open point f).
2. **Their own words empty the card.** Typing turns the lit example into blank labels, while the caption still says "HustleXP turns what you write into a clear request". It's honest, because that happens after submit, but it can read as "not understood". Watch intake starts in Gate E before changing it.
3. **Is an account needed?** Nothing on the page says. [NEED: the fact from Martin, then one FAQ line or a few words of fine print.]
4. **The demo price.** "$96.75" from "Demo Assembly Co." is the only price on the page, and "Demo" is easy to miss. Some visitors will read it as what assembly costs. That's acceptable; it's the demo's real figure.

## The designer's open points
**(a) "Describe your task" in the nav and the hero on one desktop screen.** The nav isn't sticky, so the nav button is only ever seen together with the hero's primary button. Hiding it "while the composer is visible" therefore means hiding it always.
- **Recommendation:** remove the nav button on the landing page at all widths and keep "Sign in". The hero button is the only action that screen needs. Removing it also cuts the first screen's "Describe" from three to two. Other pages keep it in the shared nav.
- If the build makes the nav sticky, show the button only after the hero leaves the viewport (a 200ms opacity change, space reserved, so nothing shifts).
- Not a score item.

**(b) "HustleXP" four times in about 330px; trust 1 and 3 both say "each quote".** Fix it in the band, not in the caption: the caption names who does the strike and should keep "HustleXP". Two deletions and one rewrite, all within the claims ledger:
- Trust 2: "Every business shows proof of insurance." ("on HustleXP" deleted).
- Trust 3: "Our team approves every quote before you see it." (the ledger says "HustleXP's Ops team approves every quote before a customer sees it").

This leaves one "HustleXP" in the band (the required "HustleXP platform fee"). Trust 3's line then adds who and what instead of restating its title. "Every" also no longer echoes trust 1's "Each quote". It needs Sebastian's OK on the deck.

**(c) Uneven band line lengths.** At 1440, 3 / 2 / 2 is normal for a top-aligned three-up; Wise's strip varies more. Leave it. At 768 it's 5 / 3 / 2, and that does look ragged. From 640 to 1023, stack the band in one column as on phones (nice-to-have 5). Trust 1 is long by Sebastian's choice (scope and time moved there from step 2), so don't cut it for layout.

**(d) The cleaner's back on the frame edge at 1440.** I agree with the designer.
- Moving the photo for 24px of air behind her brings the counter's bright tip within 24px of the column.
- I measured the counter at 33px clear of the column at 1440 and 24px at 1280. The body crop at the edge reads as a crop, not a tangent.
- Keep it until the bookshelf photo arrives. When it does, frame it with at least 24px of air on the subject and on the column side.

**(e) Service tiles say "Get a quote".** Keep it.
- The deck's rule covers the general entry point (nav, hero, footer). The deck's Services section names "Get a quote" as the card action.
- A tile asks for something specific (a quote for moving help, pre-filled), and "Get a quote" says exactly that. Using "Describe your task" on six tiles would put the same label on the page nine times and blur it.
- On phones the action line is already hidden and the whole tile is the link.
- Add one line to the deck saying the tiles are the exception, so the build doesn't "fix" it.

**(f) The composer has no `name` (Martin).** It must be fixed before launch, though not before approval.
- Carry the task to /get-help and pre-fill the intake from it.
- Prefer a POST or a client-side handoff (`sessionStorage`) over `?task=` in the URL. People type addresses and phone numbers into this box. A GET puts them in server logs, analytics page URLs and referrers. It also puts up to 2,000 characters in a URL.

## What's left
### Must fix before approval
None. The page scores 22/22, and every round 2 item that a designer could fix has landed.

### Before the build ships (owners, not the designer)
1. **Composer carry-over (Martin), all widths:** a `name`, and the handoff by POST or `sessionStorage` (open point f).
2. **Montage heading (Sebastian), all widths:** decide between the fallback "Yard work, painting, moving, mounting and more." and reconfirming "Real jobs, done by local businesses." after Gate B.
3. **Gates B and C on this page:** the same five people, one sitting.

### Nice to have (most valuable first)
1. **How it works, step 2, all widths.** Add the v3 quote row "Note from the business" with "Assembly and wall anchoring, about two hours. We bring our own tools." It's a real v3 string. It shows trust 1's "scope" and "time" on the page. At 1280+ it also fills the roughly 42px left at the bottom of step 2's card. Then pin step 3's caption to the card bottom, or let its photo take the slack, so step 3 has no empty bottom either.
2. **Trust band, all widths (deck, Sebastian).** Trust 2 "Every business shows proof of insurance."; trust 3 "Our team approves every quote before you see it." (open point b).
3. **Nav, 640 and up.** Remove "Describe your task" from the landing page's nav (open point a).
4. **Phone quote crop, 390.** Let the breakdown's label column take the space it needs (`grid-template-columns: 1fr auto`, or `white-space: nowrap` on the value). Then "Separately stated sales tax / Confirmed at checkout" wraps on one side at most.
5. **Trust band, 640–1023.** One column, as on phones, instead of 5 / 3 / 2 lines.
6. **Hero, 1280×800 laptops** (a browser window about 700px tall). The lit card ends at 757, so its bottom is cut there. Accept this unless analytics show many windows under 760px tall. If they do, spacing alone won't recover the roughly 60px needed (the 24px caption gap and the top padding give about 40px). It would need a structural change, such as a smaller headline at 1280–1439, so make it a deliberate decision.
7. **Waiting card, all widths.** For the first 1.7 s the reserved title slot shows as a blank 36px band above "Job details". Either let the title slot collapse while waiting and accept a 36px shift on fill (it's a state change on the 320ms step), or keep it as it is. This is a judgement call, and the current version is defensible.
8. **Asset (Sebastian): the dusk bookshelf photo.** It fixes, at once:
   - the cleaner's back on the frame edge at 1440;
   - the cut pendant;
   - the counter tip under the caption at 1024;
   - Gate A's still frame.
9. **Deck housekeeping:** add the placeholder and example card strings; note the tiles' "Get a quote" exception; note that the demo's $6.75 on $90.00 makes the fee percentage computable.

Related: [[Round-2-Review]] · [[Round-1-Review]] · [[Round-0-Review]] · [[Landing Page]] · [[Quality Scorecard]] · [[Brand from the Mark]] · [[Landing References]] · [[Landing Copy Deck]]
