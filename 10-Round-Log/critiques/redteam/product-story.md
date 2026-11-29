# Red team: product storytelling and the AI intake demo

Lens: does the landing page show HustleXP's real differentiator, the AI chat intake and the chain behind it? Target: `09-Prototypes/north-star/r3/index.html` (scored 22/22 by our own pipeline). Product studied read-only: `/home/claude/wt-states` @ `a0c8dc7` (V4 intake in `src/features/get-help/conversation/v4/`, conversation parts in `src/features/get-help/conversation/`, /demo in `src/features/demo/`).

## Verdict

The page doesn't show the product. HustleXP's one differentiator is a conversation: you write something vague, it asks the right question, and the request comes together as you answer. The page never shows HustleXP asking a single question. There are **zero assistant questions anywhere on the page** (grep: the only question marks are in the FAQ and section headings). The hero is a placeholder string typed into a textarea in about 1.5 s, followed by a card that fills in three values (title, item, room). That's a form autocomplete. It isn't a conversation, there's no AI voice, and nothing comes after it: no quote arriving, no Ops review, no approve step. Thumbtack's 2026 homepage has the same "describe your problem" box over a photo, so r3 is, at best, at parity with a competitor that has 300K pros. Sebastian's 4/10 is fair. On product storytelling alone I'd give it a 3.

## 1. What the page actually shows (brutal)

| Moment in the real product | On r3? | Evidence |
|---|---|---|
| Customer describes a job in plain words | Faked as a placeholder animation | `strike-input` types `EXAMPLE` into `ta.placeholder` (LEAD 240 ms, 20 ms/char, about 2.3 s total), then holds. The field stays empty. Captures: `r3-hero-1440-300ms/1200ms/3200ms.png` |
| **AI asks a smart follow-up question** (the differentiator) | **Absent** | No assistant question anywhere. The product's own question ("How tall is the bookshelf, and does it need to be anchored to the wall?") already exists as a crop (`05-References/product-states/ps-customer-intake-conversation-crop.png`) and was dropped. |
| Thinking state (the orb, "Reading your message") | Absent | Product: `IntakeOrb.tsx`, `thinkingSteps.ts` |
| Request card assembling turn by turn | Faked: one card with three values that appear on a 160 ms stagger after the typing. It doesn't grow with answers. | The real overview updates per turn ("Understood so far" → "Work in this request", `DemoIntake.tsx`, `understoodRows`). |
| Visitor's own words | **Thrown away** | When the visitor types, the card goes blank and unlit (`r3-hero-1440-visitor-typed.png`), so the page answers your words with an empty card. Worse, the `<textarea>` has **no `name`**, so `GET /get-help` sends nothing. `/get-help` doesn't read a query string or router state for a prefill either (`pages/GetHelp.tsx` reads only error/recovery state). Every visitor who types in the hero has to type it again. The service tiles' `?service=` links are also ignored by `/get-help`. On a page whose stated KPI is intake starts and completions, this is the worst bug on it. |
| Quotes arriving from businesses | Static inert crop, How it works step 2 | Never shown arriving |
| HustleXP Ops reviews every quote | One sentence in the trust band | The product has the beats ("HustleXP reviews every quote before you see it", "HustleXP checks the price, scope and timing", `story.ts`). None are shown as UI. |
| Approve and pay | The "Choose" button inside an inert crop | No checkout moment |
| Status tracking | Tracker inside the proof crop | OK as a still |
| Proof photo | Step 3 crop | OK |
| Completion code (the trust mechanism: the business is finished only when you give the code) | **Absent** | `ps-customer-completion-code-*` exists |
| Business side / Provider OS | Text band and a button | `ps-business-request-card`, `ps-business-quote`, `businessStoryScript` (opportunity → release → payment → payout) all exist |
| /demo (the most persuasive asset we own) | A text link at the bottom of How it works | |

Phone (390) makes it worse. How it works is an accordion that **opens on step 2 (the quote) and hides step 1 (the intake)** (`r3-how-390.png`). On a phone, the differentiator is collapsed by default.

Step 1's crop at 1440 shows a customer answer ("About six feet tall…") followed directly by "Here's the work in your request…". It's an answer to a question that's been cut out. It reads as a non-sequitur and shows that the crop was made from the wrong frame.

## 2. Why the pipeline couldn't see this (root causes in our own rules)

1. **Our rules outlaw the thing Sebastian wants.** `02-Tokens/Motion.md`: "Nothing else loops: not a photo rotation, not a typing demo", "nothing over 400ms", and Home's "one hero moment" is assigned to **the night-sky footer loop**, not the intake. The live site's How it works intake demo was put on the Remove list. The scorecard (#11 Motion) gives a 0 to "the intake demo retyping". So every pass was rewarded for removing product storytelling.
2. **Scorecard #8 "Product as illustration"** is passed by *any* product component built in code. It doesn't ask whether the illustration shows the differentiator, or whether it moves through the story. Three inert crops scored 2/2.
3. **"Inert, static crops" became the house style.** Landing-Kit makes the illustration buttons secondary and the crops `inert`. That's correct for violet discipline, but it locked in "pictures of screens" instead of "the product playing".
4. **Nobody checked the hand-off.** No check followed a hero submit through to `/get-help`.

Fix in the rules (for whoever owns the vault): Motion.md should name **the intake conversation as Home's hero moment**. It plays once, stops, has a pause control and a full reduced-motion still. The night sky stays as an ambient loop in the footer only. Add a scorecard line along the lines of "Shows the differentiator in motion: the question, the card growing, the quote arriving", where 0 means the AI never speaks.

## 3. The ideal hero: "the conversation over the work"

### Concept
One story, told in about 15 s, using the product's own components and the /demo scripts word for word: **you write a vague sentence → HustleXP asks → you answer → the request card builds → a business quotes → HustleXP reviewed it → you choose.** The photography shows the end of the story (the business doing the work). The floating UI shows how you got there. It's Airtasker's become-a-tasker composition (worker photo with "Payment received $179" and "New job alert!" cards floating over it) with the floating cards replaced by our conversation, request card and quote.

**Script: the `cleaning` scenario from `features/demo/scenarios.ts`, verbatim**, because it matches the approved hero photo (`assets/round-4/B/r4-B-hero-cleaner-v1.webp`). The photo and the conversation then tell one story. The bookshelf story stays in How it works.

- You: "I have guests coming this weekend and need my place cleaned."
- HustleXP: "How many bedrooms and bathrooms does your home have?"
- You: "Two bedrooms and one bathroom."
- HustleXP: "Anything that needs extra attention, like the kitchen or floors?"
- You: "The kitchen and the bathroom, please. I have the cleaning supplies."
- HustleXP (`V4ReadyCard`): "Here's the work in your request. Add or correct anything below, or continue to the details." The card: **Clean a 2-bedroom, 1-bathroom home**. Job details: Bedrooms 2, Bathrooms 1. Materials & tools: Cleaning supplies (You supply). Instructions: Give the kitchen and bathroom extra attention.
- Quote: **Demo Cleaning Co.**, service price $160.00, HustleXP platform fee $12.00, quote before tax **$172.00**. Note: "A full clean with extra time on the kitchen and bathroom, using your supplies."

Every string above already exists in the product or the scenario. Nothing is written for the landing page. The fee amount is shown, never a percentage (copy sign-off, Nov 24).

### Composition at 1440 (container 1320, 12 columns, 24 gutter)
- **Left, 5 columns (about 520 px):** H1 "Your to-do list, handled." (Manrope 800, 64/68). Lead (one line). Then the scenario chips, labelled "Try an example:" (Clean before guests · Assemble a bookshelf · Mount a TV · Fix a dripping faucet · Mow and weed: the five scenarios in `scenarios.ts`, secondary chip style, 40 px tall). Fine print "Nothing is booked until you approve it." Text link "Try the full demo, no sign-in" → /demo.
- **Right, 7 columns: the stage, 760 × 640.** The photo frame fills the stage (20 px radius, the cleaner on the right third, dark kitchen on the left). Three product surfaces float over it, opaque product dark (`#0b0910`, 1 px `rgba(139,92,246,.16)` hairline, no blur, no glass, no glow):
  1. **Conversation panel**, 400 × 560, overlapping the photo's left edge by 80 px (it straddles the column gap, like Airtasker's earnings card), top 40. Header: the mark, "New request", a small grey **"Example"** tag and a Pause/Replay icon button (44 px hit area). The body is the real transcript: customer bubbles on the right (`Bubble` customer style), HustleXP's lines as plain text on the left (`assistantTextClass`), the `Thinking` row with the orb. Footer: **the real composer** (`Composer`, chat variant). This is the page's one input: see Interactivity.
  2. **"Understood so far" card**, 280 wide, pinned top-right of the photo (24 in from the edge). This is the product's desktop overview (`ConversationChecklist` work list), so it's true to the product. It changes in place each turn: "Clean a home before guests" → "Clean a 2-bedroom, 1-bathroom home" with "2 details" → its label flips to "Work in this request".
  3. **Quote card**, 320 wide, bottom-right, overlapping the photo's bottom edge by 48 px. It appears only in act 3. Business header, "Quote before tax $172.00", "Reviewed by HustleXP", and a secondary "Choose Demo Cleaning Co." button.
- The stage's one violet element is the composer's Send button once there's text (the page's one primary). The illustration buttons stay secondary (Landing-Kit rule).

### Composition at 390
The phone hero *is* the intake screen, because that's what the product looks like on a phone.
- H1 at 36/40 (two lines), lead cut to one line, then the stage straight away, so the first viewport (844) shows the conversation starting.
- **Stage:** a photo strip 358 × 200 (the cleaner's hands on the counter, crop from the right half). The conversation panel overlaps it from 120 px down and runs full width (358). Its transcript area is fixed at 360 px and scrolls itself to the newest line, and the composer docks at the bottom of the panel. The "Understood so far" card becomes one line in the panel header ("Understood: Clean a 2-bedroom home", with the detail count as a pill), which expands into the work list on tap. The quote card lands below the panel (it doesn't overlay the transcript), and the page doesn't auto-scroll to it. A small "Quote arrived ↓" pill appears in the panel instead.
- Chips sit under the stage in a horizontally scrolling row (snap, 44 px tall).

### Sequence and timing (autoplay plays once, then holds)
It starts when the stage is at least 50% in view **and** fonts are ready (600 ms cap). Delays reuse the product's own `replyDelay()` (`min(1600, max(700, 500 + chars × 12))`) so the demo has the product's pace. Typing in the panel composer runs at 22 ms per character, in the placeholder colour, with the "Example" tag. Messages enter with a 200 ms fade and a 4 px rise, and the card updates use the slow token (320 ms), on one easing curve, `cubic-bezier(0.2,0,0,1)`.

| t (s) | Act | What happens |
|---|---|---|
| 0.0 | 1 Ask | Empty panel. The "Clean before guests" chip shows as selected. |
| 0.3 to 1.7 | | Message 1 types into the panel composer |
| 1.9 | | Send pressed (120 ms), the bubble rises into the transcript |
| 2.1 to 3.2 | | Orb with "Reading your message" (1124 ms) |
| 3.2 | **The moment** | "How many bedrooms and bathrooms does your home have?" appears. At the same time the overview card appears with "Clean a home before guests" |
| 4.4 to 5.1 | | "Two bedrooms and one bathroom." types and sends |
| 5.3 to 6.6 | | Thinking (1268 ms) |
| 6.6 | | Q2 appears. The overview title rewrites in place and Bedrooms 2 and Bathrooms 1 tick in (80 ms stagger) |
| 7.8 to 9.3 | | Message 3 types and sends |
| 9.5 to 10.9 | | Thinking (1400 ms) |
| 10.9 | 2 Request | `V4ReadyCard` appears in the transcript (`hx-reveal`) with the full work list. The overview label flips to "Work in this request" |
| 12.2 | 3 Quotes | Time-skip chip over the photo: "Later: a business quotes". Small text under it, from the product's own hint: "Quotes usually take hours. The demo shortens the wait." |
| 12.9 | | Beat: "Demo Cleaning Co. sent a quote" |
| 13.6 | | Beat with a check: "HustleXP reviewed the quote" (`story.ts`) |
| 14.2 | | The quote card lands (fade, 8 px rise, 320 ms) |
| 15.4 | 4 Approve | "Choose Demo Cleaning Co." shows a press state (no fake cursor). The card becomes "Selected. Payment comes next." with "Review & pay", in the product's strings from `customerSteps.ts` |
| 15.6 → | Hold | Panel composer placeholder: "Describe your task in your own words". Send becomes muted. A Replay icon replaces Pause. Nothing loops. |

### Interactivity (what the visitor can do)
- **Click any chip:** the stage resets and plays that scenario's script (the 5 scripts from `scenarios.ts`, quote numbers from the same file). The photo swaps only if there's an approved photo for that job; otherwise it stays. The Approved-Assets rejects (TV, movers, leaves) need fixing first.
- **Step through it yourself:** while an example is playing, clicking Send (or pressing Enter) on the prefilled scripted message sends it right away and skips that beat's typing. This is exactly /demo's model ("Your messages are written for you", a read-only prefilled composer, `DemoIntake.tsx`). The visitor gets a **scripted reply to a scripted message**, and that's honest.
- **Type your own words:** a pointerdown, focus or keydown in the composer stops the script at once, clears the example text and makes the field the visitor's (r3 already does this part right). On Send, the panel shows the visitor's bubble and the orb with "Opening HustleXP…", and then it **hands off to `/get-help` with the text prefilled**, where the real model asks the real first question. **No fake AI reply to free text, ever.** A keyword-matched canned reply would be a lie the first time someone types something odd.
  - This needs a product change (Martin): `/get-help` accepts the description (for example `?d=` or router state `{ raw }`) and either prefills the landing composer or sends it directly. V4 requires sign-in (`v4/api.ts`: "V4 has no anonymous path"). An anonymous visitor gets the V2/V3 conversation, which still asks questions, so a prefill alone is enough to keep the promise.
  - Phase 2 (optional): run the real first turn inside the hero (anonymous `classifyIntake`). That's truly live, but it costs model calls on every landing visit, needs the existing abuse protection (`protectedIntakeCall`) and can take 5 to 14 s (`thinkingSteps`). Don't block v1 on it.
- **Pause control (WCAG 2.2.2):** visible from t=0 in the panel header. Hovering or focusing inside the stage also pauses. Leaving the viewport pauses, and coming back resumes (it doesn't restart).
- Keyboard: the chips are buttons with `aria-pressed`. The transcript is `role="log"` with `aria-live="polite"`, as in the product. The quote card and overview are `aria-hidden` mirrors while they animate, and once the stage settles, one sentence summary goes to the live region ("Example: Demo Cleaning Co. quoted $172.00 before tax.").

### Reduced motion and no JS
- `prefers-reduced-motion`: no typing and no autoplay. The stage renders the **finished** cleaning conversation statically: all three exchanges, the ready card, the overview as "Work in this request", and the quote card in its selected state. Chips swap the whole finished state instantly (no crossfade). There's no Pause button, because nothing moves. The orb stays still (the product already does this).
- No JS: the same finished state is in the markup. The composer is a real `<form action="/get-help">` with `name` set.

### Truthfulness (non-negotiable)
- "Example" tag on the panel at all times, and one fine-print line under the stage: "An example of the HustleXP request chat. The business, prices and times are made up."
- Every assistant string comes from the product or `scenarios.ts`. Nothing is written for the landing page.
- Time compression is said out loud (the time-skip chip). The page never implies instant quotes.
- The Ops review beat uses the product's words and appears before the quote lands, because that's the real order.
- **Photo risk (call for Sebastian):** a quote from "Demo Cleaning Co." floating over a generated cleaner implies she *is* that business. Taste-Principles says never present generated people as real providers. "Demo" in the business name plus the Example tag is probably enough, but it's his call.
- Don't print a fee percentage. Note that the demo's fee ratio (7.5%) may not match pilot pricing ("payout + 10%" in memory), so check it before any number appears near a pricing claim.

### Build notes
- **Reuse the product components and don't re-draw them**: `Bubble`, `Thinking`/`IntakeOrb`, `Composer`, `V4WorkList`, `V4ReadyCard`, the proposal card and `CheckoutPriceSummary` styling, rebuilt to DESIGN v3 like Product States v3. Drive them with a ~150-line timeline (an array of `{at, action}`), the same idea as `simulation.ts`/`story.ts`. No video, no Lottie and no Higgsfield. It has to be real DOM so it stays sharp, accessible and translatable.
- Under 20 KB of JS for the timeline. No layout shift: the panel has a fixed height and the transcript scrolls itself.
- Capture checks for every pass: frames at 0, 3.2, 6.6, 10.9, 14.2 and 15.6 s at 1440 and 390, the reduced-motion still, an interrupt frame (the visitor types at 5 s), and a hand-off test showing the text arrives in /get-help.

## 4. Every other section → the product moment it should show

| Section | Shows today | Should show (product moment) | Needs |
|---|---|---|---|
| Trust band (3 items) | Text only | Each item gets a 64 to 80 px product crop above it. **See the price first:** the price-details rows (Service price / HustleXP platform fee / Quote before tax). **Every quote reviewed:** the business-side status line "HustleXP checks the price, scope and timing", then "Quote approved for release" (`story.ts`). **Insured businesses:** there is **no customer-facing insurance badge in the product** (insurance appears only in Ops/business compliance: `OpsCredentialReview`, `BusinessComplianceChecklist`, "Reviewed by HustleXP staff"). | Martin: add "Insured, checked by HustleXP" to the quote card's business header, so the claim is visible where the customer decides. Until then, show the business compliance row "Proof of insurance, reviewed by HustleXP staff" as a business-side crop and label it as such. |
| Services (tiles) | Characters plus "Get a quote" links that `/get-help` ignores | For the five services that have scripts, hovering or focusing a tile shows the service's **first follow-up question** as a speech line (for example Lawn care → "Roughly how big is the lawn, and how many flower beds are there?"). Clicking loads that scenario into the hero stage, or goes to `/get-help` prefilled with the opening line. Tiles without a script show no question. Don't invent one. | The prefill change. Map tiles to scenarios. |
| How it works | 3 inert crops; step 1 has no question; phones hide step 1 | 5 moments, sticky-scroll on desktop (the Airtasker/Linear pattern: copy on the left changes, one product frame on the right swaps states), a vertical stack on phones with **all steps open** and no accordion: (1) **Describe and answer** (the bookshelf conversation *with* "How tall is the bookshelf, and does it need to be anchored to the wall?", the existing crop), (2) **HustleXP reviews the quote** (the Ops beat, from the business side), (3) **Choose and pay** (the quote with price details, then the checkout "Pay $96.75" summary), (4) **Track it** (the tracker: Scheduled → In progress), (5) **Proof, then your code** (proof photo plus "Completion code 246 810": "the job is finished only when you give the code"). | Rebuild the completion-code crop to v3 (the current one has caps eyebrows and a monospace code). Use one job (the bookshelf) throughout. |
| "Real jobs, done by local businesses." (montage) | A generated montage under the headline "Real jobs" | **Truth problem**: "Real jobs" over AI-generated footage pairs generated people with a claim, which breaks the Taste-Principles rule. Either retitle it (no "real"), or turn the section into the **proof moment**: the montage with one product overlay, "Proof ready for review" with the job title, plainly labelled as an example. | Copy change. An overlay card component. |
| For businesses | A text band and a button | Its own mini-stage with the same composition, from the business side, playing `businessStoryScript` (this all exists): "New request: Assemble a 6 ft bookshelf" (the customer's own words above the structured card, which is the point for businesses: *requests arrive already scoped*) → "Your quote $90.00" → "HustleXP checks the price, scope and timing" → "Customer paid. The job is yours" → "Payout released". Add one line on Provider OS ("Bring your own clients: quote them in the same dashboard") **only once it ships**; today it's invite-link plus quoting, in discussion. | Rebuild `ps-business-request-card`, `ps-business-quote` (fix bug #5's "Pending" figures first) and the payout state to v3. The photo should be a business owner, not a solo worker (businesses only). |
| FAQ | Text | Fine as text. "What if something goes wrong?" could link to the corrective-work and support path. Add "Try the demo" in the "What can I ask for?" answer. | None |
| Footer | Night sky | Leave it. It isn't the product story. | None |
| Nav | "Describe your task" | Add "Demo" as a nav link (Martin's tutorial decision: "lives at /demo with a navbar link always shown"). | None |

## 5. Reference sites to study (verified 2026-11-24 with live captures)

Captures: `/home/claude/north-star/redteam/product-story-shots/refs/` (sheets: `sheet-1440.jpg`, `sheet-t2.jpg`, `sheet-390.jpg`, `sheet-more.jpg`).

| Site | URL | What to study | Status |
|---|---|---|---|
| **Superhuman** | https://superhuman.com/ | **The closest match to the target.** A portrait photo with floating AI chat panels: an assistant line ("Would you like me to find a good time?"), a user reply bubble ("yes!"), time-slot chips and a composer ("book it for monday"), all over photography. Further down, "Inline suggestions" and "Context-aware chat" bento tiles each hold a real UI state. | Captured 1440 and 390, plus scroll frames |
| **Sierra** | https://sierra.ai/ | Full-bleed human video hero with **one chat bubble that types itself** over the footage ("Oh, thanks for letting me know…"). This is restraint: one line of AI over a human moment. | Captured. The bubble text changes between frames 4.5 s and 7.5 s |
| **Decagon** | https://decagon.ai/ | A hero with rotating agent messages ("I've applied your membership perks.", "Extending your rental for the weekend."). On phones a single message pill cross-fades at the bottom of the hero. **The dark "Build / Optimize / Scale" sections**: a violet user bubble ("Hi, I want to request a refund") above a procedure card on a dark ground. That's nearly our palette, and the best model for an "Ops review" or "business side" section. | Captured, including scroll frames |
| **Thumbtack** | https://www.thumbtack.com/ and https://www.thumbtack.com/guide/content/a-first-look-at-our-new-ai-powered-experience | **The competitor benchmark.** The hero is "Describe your project or problem, be as detailed as you'd like!" over a home photo, which is what r3 is now. Their April 30, 2026 AI experience asks tailored follow-ups (their own example: "Is the leak coming from the base or the handle?", almost our faucet script) and produces "a clear project summary you can confirm or tweak". **So the intake alone isn't our moat. The story has to carry the whole chain** (scoped request → insured businesses quote → HustleXP reviews every quote → pay → proof → your code). | Captured. Launch: [Business Wire, 2026-04-30](https://www.businesswire.com/news/home/20260430186888/en/Thumbtack-Introduces-AI-Powered-Experience-to-Reinvent-How-Homeowners-Care-for-Their-Homes) |
| **Lindy** | https://www.lindy.ai/ | A composer hero with **example chips under it** ("Chase invoices", "Answer leads", …) that fill the composer. That's the pattern for our scenario chips. | Captured |
| **Intercom / Fin** | https://www.intercom.com/ and https://fin.ai/ | Paired screenshots of the same issue from both sides (Fin in the messenger, the agent's inbox): our customer-side and business-side pairing. Fin's hero itself is an abstract render, so don't copy that. | Captured (cookie banner covers part) |
| **Linear** | https://linear.app/ | A dark hero with a real app frame that fades into the page. Its sticky scroll-driven how-it-works is the model for section 4. | Captured |
| **Granola** | https://www.granola.ai/ | A product window plus video-call tiles floating over a colour field. A quiet example of floating real UI. | Captured |
| **Airtasker** (Sebastian's board) | https://www.airtasker.com/ (blocked by Cloudflare for automated capture; use the board's `05-References/external/airtasker-become-tasker.png` and `05-References/landing/ref-howitworks-airtasker-*`) | The composition itself: worker photo plus 2 product cards plus 1 chip. How-it-works with one phone screen per step. | Board files only |
| Angi | https://www.angi.com/ | The anti-reference: a search box on a photo, and nothing about the product. | Captured |
| Perplexity | https://www.perplexity.ai/ | Couldn't verify (Cloudflare challenge). Not essential. | Not captured |

## 6. Dependencies to raise with Martin (product, not landing)
1. **`/get-help` accepts a prefilled description** (query or router state) and the hero form submits it. Without this, every hero interaction leaks.
2. **Insurance visible on the quote card** ("Insured, checked by HustleXP"), so the trust claim has a product moment.
3. Product States bugs #4 (business "Proposal sent: with the customer" while still in Ops review) and #5 ("Pending" figures) block the business-side stage.
4. Phase 2, optional: a live first model turn on the landing page (cost, abuse protection, latency).

## Captures made
`/home/claude/north-star/redteam/product-story-shots/`
- `r3-hero-1440-{300,1200,2000,3200}ms.png`, `r3-hero-390-{300,1200,2000,3200}ms.png`: the whole r3 "demo" (finished by about 2.3 s)
- `r3-hero-1440-visitor-typed.png`, `r3-hero-390-visitor-typed.png`: the visitor's words produce a blank, unlit card
- `r3-how-1440.png` (step 1 answer with no question), `r3-how-390.png` (intake step collapsed on phones)
- `ps-crops-sheet.jpg`: existing product crops we already have and don't use (the question, the business request card, the business quote, the completion code)
- `refs/`: 1440 and 390 captures of the reference sites above, plus contact sheets

## Single most important recommendation
**Make the hero the real intake conversation playing once over the photo: the follow-up question, the card growing, a quote arriving with "HustleXP reviewed the quote", then Choose.** Build it from the product's own components and the /demo cleaning script word for word, with a Pause control, an "Example" tag and a full static reduced-motion state. **Wire its composer so the visitor's own words carry into `/get-help`.** To make this allowed, change Motion.md so Home's one hero moment is the intake conversation, not the night sky.
