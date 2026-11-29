---
tags: [hustlexp, design, references, landing]
---
# Product States v3

Four customer states from the /demo flow ([[Product States]]), rebuilt in code to [[DESIGN]] v3 as static specimens for the landing page's how-it-works steps, plus an audit of the product bugs the captures showed. Built 2026-11-23 from `dev` @ `a0c8dc7` (`/home/claude/wt-states`, read-only; nothing in the repo was changed).

**Specimen file:** [states.html](09-Prototypes/product-states-v3/states.html). Self-contained: it links `../../02-Tokens/tokens.css`, a local copy of Manrope (`manrope-variable.ttf`) and the demo's proof photo (`proof-bookshelf.webp`, copied from `public/demo/`). No scripts, no network. Each state is shown at phone width (390), at a desktop card width (640) and as a **landing crop** inside a how-it-works step frame (420 wide). The components switch layout with container queries, so the same markup is the phone card and the desktop card.

**Demo data, not real.** One pretend job (assemble a 6 ft bookshelf), one pretend business (Demo Assembly Co.), the demo's prices ($90.00 service price, $6.75 HustleXP platform fee, quote before tax $96.75) and the demo's proof photo. No people are named, no ratings or review counts appear. The specimen page says this at the top.

**One timeline everywhere:** request sent Tue, Dec 1; quote expires Thu, Dec 3; service Sat, Dec 5, morning; proof sent and completion confirmed Sat, Dec 5. Years are left off so the landing illustrations don't date (the product shows the year; see Open questions).

## What changed from the captures (all states)
- Sentence-case labels in muted text; no uppercase violet eyebrows, no violet left bars, no gradient panel glow.
- **One status signal per card.** Quote card: the "Available" pill. Task panel: the progress tracker (the title says the same thing in words). The SCHEDULED / COMPLETED chips and the "Current workflow" / "Current state" eyebrows are gone.
- One flat `#7C3AED` primary per card, 48px, 7px radius, white text (5.7:1), no sheen, no arrow, no hover lift. Every other action is a secondary button or a `#B69CFF` text link. The muted Send (empty composer) and violet Send (text typed) follow [[Composer Input]].
- The tracker is neutral (ink lines, not violet), every step's track is the same height (fixes the raised "Complete"), and the "Current state" caption is replaced by the bold current label plus `aria-current="step"`.
- Money uses tabular figures; the completion code uses Manrope with tabular figures instead of a monospace face.
- Landing crops are `inert` (illustrations, not controls).

## 1. Intake
The composer with the example request typed in, then the request card built from the conversation (`V4IntakeCards.tsx`, `V4WorkList.tsx`).

![[psv3-state-intake-1440.webp]]
Phone: [[psv3-state-intake-390.webp]]
Landing crop (step 1, "Tell us what needs doing"): ![[psv3-crop-intake.png]]

| Before | After |
|---|---|
| Uppercase violet group labels (JOB DETAILS, MATERIALS & TOOLS, INSTRUCTIONS) | Same words, sentence case, muted |
| Send and Continue to details: darker violet, light border, 10px radius | The one primary style; Send muted until there is text |
| Everything else | Unchanged product strings ("What can we help you with?", "Here's the work in your request. Add or correct anything below, or continue to the details.", "Add or correct anything") |

## 2. Quote card
The customer's view of one quote with the price details open (`DraftDetail.tsx` proposal card, `customerFinancialPresentation.ts`).

![[psv3-state-quote-1440.webp]]
Phone: [[psv3-state-quote-390.webp]]
Landing crop (step 2, "Approve the quote"): ![[psv3-crop-quote.png]]

| Before | After |
|---|---|
| "No reviews yet" under the business name | Removed (nothing is shown until a business has reviews) |
| "Message →" | "Message" |
| "View price details" while open, no disclosure marker | "Price details" with a chevron that turns (the open label `CheckoutPriceSummary` already uses) |
| Separately stated sales tax: "Not confirmed here" | Separately stated sales tax: "Confirmed at checkout" (matches the note above it) |
| No total row | Bold total row "Quote before tax $96.75", the same label as the headline figure (Wise pattern) |
| "Available: Nov 26, 2026" | "Timing: Sat, Dec 5, morning". "Timing" is the label the same component uses for attached quotes; the date bug is fixed; the requested daypart is shown, as the pay page and task page do |
| "Proposal note" (italic, violet side bar) | "Note from the business" (customer copy says quote, not proposal) |
| AVAILABLE pill, "Expires Nov 28, 2026" | "Available" pill, "Expires Thu, Dec 3" (before the service date) |
| "Choose Demo Assembly Co. →" (sheen, `#6420d1`) | "Choose Demo Assembly Co." (flat `#7C3AED`) |
| Landing crop only | Timing moves into the header line ("Sat, Dec 5, morning") and the note, status row and "Not interested" are left out, to keep the crop short |

## 3. Scheduled, then in progress
The customer task page's workflow panel with the appointment (`TaskDetail.tsx` workflow panel and record facts). The customer page doesn't change while the business works, so "In progress" is the same panel with the tracker moved on, using the product's IN_PROGRESS copy.

![[psv3-state-scheduled-1440.webp]]
Phone: [[psv3-state-scheduled-390.webp]]
Landing crop (step 3, "Follow it to done"): ![[psv3-crop-scheduled.png]]

| Before | After |
|---|---|
| CURRENT WORKFLOW, CURRENT STATE, WHAT HAPPENS NEXT eyebrows; SCHEDULED chip; "Current state" under the step | Removed; the tracker is the status signal |
| "Friday, November 27, 2026 · morning" | "Saturday, December 5, morning" (comma, no middle dot) |
| "The business will start the task when work begins. The status will update here automatically." | "The status updates here when the business starts the task." |
| In progress: "…Keep this page available for updates from the business." | Dropped; the product's next-step line follows instead ("When the work is finished, the business will submit completion proof for you to review.") |
| "Message →" in the side panel | "Message", next to the business name in the appointment box |
| Appointment controls in the side panel | "Request a new date" text link (the control's own label in `TaskSchedule`) |

## 4. Proof ready, then completed
Proof to review with the completion code, then the completed panel (`TaskDetail.tsx`, `TaskProofReview.tsx`). There is no violet button here: the customer's action is sharing the code.

![[psv3-state-proof-1440.webp]]
Phone: [[psv3-state-proof-390.webp]]
Landing crop (step 3, "Follow it to done"): ![[psv3-crop-proof.png]]

| Before | After |
|---|---|
| ACTION AVAILABLE "Review the completed work / Check the business's completion proof before confirming the job." | Removed; it repeated the panel title "Proof ready for review" |
| COMPLETION CONFIRMATION lead-in "Your completion code is below. Share it with the business only when the agreed work is complete to confirm completion." | Removed; the code box keeps one instruction |
| "Share this code only after you are satisfied that the agreed work has been completed." | "Share this code with the business only after you are satisfied that the agreed work has been completed." |
| COMPLETION CODE (violet caps), monospace code | "Completion code", Manrope tabular figures |
| "Task completed" twice, COMPLETE eyebrow, COMPLETED chip | "Task completed" once, as the panel title |
| "Completed Nov 23, 2026" (before the Nov 27 service date) | "Completed Sat, Dec 5" |
| "You can review the business or manage any corrective-work request below." | "You can rate the business, or request corrective work if something isn't right." (the action is "Rate Demo Assembly Co.") |

## Scores ([[Quality Scorecard]])
Scored from the 390 and 1440 screenshots. avoid-ai-design on `states.html`: **0 findings** (P0 0, P1 0, P2 0) after fixes; the first run flagged the link colour as C2 (marked as the contract's link token), arrows inside the "before" column of the wording tables (CP3, reworded), and an unused green token (SD2, removed). Contrast measured from the composited colours: muted/dim text 6.9 to 9.2:1, links 6.5 to 8.1:1, pill text 8.9:1, white on `#7C3AED` 5.7:1. Focus: 2px `#B69CFF` ring with 2px offset (checked by keyboard). Targets 44px or more except inline text links in the business header (32px tall; see Open questions).

| # | Check | Intake | Quote | Scheduled | Proof, completed |
|---|---|---|---|---|---|
| 1 | Reference test | 2 | 2 | 1 | 2 |
| 2 | Hierarchy | 2 | 2 | 2 | 1 |
| 3 | Violet discipline | 2 | 2 | 2 | 2 |
| 4 | System fidelity | 1 | 1 | 2 | 2 |
| 5 | No tells | 2 | 2 | 2 | 2 |
| 6 | Truthful copy | 2 | 2 | 2 | 1 |
| 7 | Real imagery | 2 | 2 | 2 | 1 |
| 8 | Product as illustration | 2 | 2 | 2 | 2 |
| 9 | Accessibility | 2 | 2 | 1 | 2 |
| 10 | Mobile first screen | 2 | 1 | 2 | 2 |
| 11 | Motion | 2 | 2 | 2 | 2 |
| | **Score** | **9.5** (21/22) | **9.1** (20/22) | **9.1** (20/22) | **8.6** (19/22) |

No 0 on checks 1, 6, 7 or 9. Lowest points and what would raise them:
- Intake #4: the composer's 10px inner padding and 17px radius are off the 4-based scale (they're there so the 7px Send nests correctly). Raise: 12px padding and 19px radius.
- Quote #4: the 24px pill and 200px timing column are local values. #10: on a phone the "Separately stated sales tax / Confirmed at checkout" row wraps to two lines, and the full card is long. Raise: shorten the value to "At checkout" if Sebastian agrees.
- Scheduled #1: next to Airtasker's step screens, the appointment box plus tracker plus two lines is busier than it needs to be. #9: tracker labels are 12px on phones (13px is the label size). Raise: drop the second line on phones, or move the tracker labels to 13px with "Proof ready" allowed to wrap.
- Proof #2: on the phone the photo and the code box compete; nothing clearly leads. #6/#7: the proof photo is the demo's own image; its origin (photo or generated) isn't recorded in [[Approved Assets]]. Raise: confirm or replace the photo, and make the code box the clear second step under the photo.

## Bug audit
Source: `/home/claude/wt-states` @ `a0c8dc7`. "Real" means a real customer or business would see it; "demo" means only the /demo fake backend produces it. Fixes are minimal and **not applied**.

| # | Issue | Source (file:line) | Real or demo | Minimal fix |
|---|---|---|---|---|
| 1 | Quote shows "Nov 26" for a Nov 27 request | The demo sends date-only strings as instants: `features/demo/customerBackend.ts:78,117`, `businessBackend.ts:93,108,142` (`arrivalWindowStart: state.serviceDate`, "2026-11-27"). `pages/DraftDetail.tsx:2765` `formatDate` does `new Date("2026-11-27")` (UTC midnight) and prints it in Pacific time, the day before | **Demo**. The real writers send Pacific instants (`businessQuote/schedule.ts:29-31` `dateWindowStartIso`, and every test fixture uses full timestamps). Latent: the same shift would hit `formatTimestampDate` (`schedule.ts:6`), `formatProviderWindow` (`scheduling/requestedSchedule.ts:45`) and `TaskDetail.tsx:1495` if the API ever sent a date-only value | Demo: send `dateWindowStartIso(state.serviceDate)` / `dateWindowEndIso(...)` in those five places. Hardening (optional): in `formatDate`, treat `/^\d{4}-\d{2}-\d{2}$/` as a calendar date (`formatCalendarDate`) |
| 2 | "Completed Nov 23" before the Nov 27 service date | `customerBackend.ts:110`, `businessBackend.ts:119,134`: `completed_at: new Date().toISOString()` while `session.ts:13` puts the service date 4 days ahead | **Demo** | Set `completed_at` to the service day (`pacificLocalIso(state.serviceDate, 11, 0, 0)`), or move the demo's service date to today once work starts |
| 3 | "Service scope was not recorded for this historical quote…" on a fresh quote | Text: `serviceScope/AcceptedQuoteScope.tsx:14`. Trigger: `customerBackend.ts:153-154` returns `scopeStatus: 'NOT_RECORDED'` with no lines | **Demo** | Return `scopeStatus: 'CONFIRMED'` with the bookshelf line from the demo backend |
| 4 | "Proposal sent: Your proposal is now with the customer" above "HustleXP is reviewing your quote" | Static heading `pages/business/BusinessProposalDetail.tsx:694-697` (and "Waiting for customer" at 705); footer label `:753-756` from `quoteCapabilities.paymentStatusLabel` (demo text `businessBackend.ts:88`). Same static copy in `BusinessClaimDetail.tsx:261` and `provider-os/ProviderOsDraftDetail.tsx:641` | **Real**: every QUOTED proposal says it is with the customer, including ones still in Ops review | Make the heading neutral until release: description "HustleXP reviews every quote before the customer sees it.", and show "Waiting for customer" only once the quote is released (needs a review/released flag on the proposal; until then, drive both lines from `paymentStatusLabel`) |
| 4b | "Included activities: Waiting for the customer to confirm the activities for every service" | `serviceScope/ProviderQuoteScope.tsx:93-94`; demo returns `options: []`, `customerSelections: []` (`businessBackend.ts:210-211`) | **Demo** (empty scope data). Copy nit for real: with no scope options the message is misleading | Demo: return the bookshelf option and selection. Product: hide the box when `options` is empty |
| 5 | Business quote form: "Customer total Pending", "Estimated payout Pending", amber tax warning | `businessQuote/BusinessQuoteForm.tsx:346-357` (`QuoteFigures`), message `businessQuote/economics.ts:130`; demo estimate `businessBackend.ts:149-161` always returns `PARTIAL_ESTIMATE` / `CANONICAL_ADDRESS_REQUIRED` | **Demo** for this job (hard-coded partial). Real by design whenever tax for the address can't be resolved | Demo: return `COMPLETE_ESTIMATE` with tax and net. Product (optional): when partial, show `preTaxCustomerTotalCents` labelled "Customer total before tax" instead of "Pending" |
| 6a | Business task page: two stacked "PAYMENT / Payment status" blocks | `pages/business/BusinessTaskDetail.tsx:1104-1129` wraps `features/payments/ParticipantPaymentSummary.tsx:18-25`, which renders its own eyebrow and h2 | **Real** | Add a `showHeading={false}` (or `embedded`) prop to `ParticipantPaymentSummary` and pass it from the business page, keeping its "Total charged" figure |
| 6b | Customer completed panel says "Task completed" twice | Panel h2 `pages/TaskDetail.tsx:903` (`meta.title`) plus hard-coded stage h3 `:1065`; the meta's own `actionTitle: 'Completed'` (`:1225`) is unused | **Real** | Delete the stage eyebrow and h3 at `:1061-1065`, keep the description and "Completed {date}" |
| 7 | Eyebrows, violet bars, status said three times | Eyebrow `TaskDetail.tsx:899-901`, chip `:908-910` with uppercase badges in `customerWorkflowMeta` (`:1182` on, e.g. `:1193`, `:1221`), stage eyebrows `:938`, `:966`, `:1061`, `:1126`, `:1148`; bars `.hx-task-stage-mark` `index.css:4845`, `:4878`; eyebrow styles `index.css:4576`, `:4900`; chip `index.css:4597` | **Real** (styling) | Remove the panel eyebrow and chip (the tracker stays); hide `.hx-task-stage-mark`; stage eyebrows become nothing or a sentence-case label |
| 8 | Sheen stripe, arrows, off-brand violet on primaries | Choose: sheen span `DraftDetail.tsx:2229-2231`, fill `#6420d1` `:2223`, arrow `:2239`; Review & pay arrows `:2282`, `:2299` (sheen spans `:2278`, `:2295`); Submit proposal: `hx-proposal-submit::before` sheen `index.css:2154` and gradient `:2148`, arrow `BusinessQuoteForm.tsx:331-335`; global `.btn-primary` gradient `index.css:629` and hover lift `:668-671`; intake buttons `get-help/conversation/conversationStyles.ts:23` (`rounded-[10px]`) | **Real** (styling) | Use the flat `.btn-primary` (`#7C3AED`, hover `#6D28D9`, 7px) everywhere; delete the sheen spans, `::before` sheens and arrow glyphs; drop `rounded-[10px]` from `primaryButtonClass`; remove the hover `translateY` |
| 9 | Tracker: "Complete" sits higher; "Current state" wraps | `components/DetailProgressBar.tsx:34-36` renders no dot on the last step, and `.hx-detail-progress-track` (`index.css:7885-7889`) has no fixed height, so that track is 2px instead of 6px | **Real** | `.hx-detail-progress-track { min-height: 6px; }`. Drop the "Current state" caption (`DetailProgressBar.tsx:4`) or give it `white-space: nowrap` |
| 10 | Customer and business use different step words | Customer `TaskDetail.tsx:914-922` (Scheduled, In progress, Proof ready, Complete); business `BusinessTaskDetail.tsx:1541-1545` (Accepted, In progress, Proof sent, Complete) and title "Ready to begin" `:620` | **Real** (consistency) | Share one label list. Suggest Scheduled, In progress, Proof sent, Complete on both sides, with the business title "Ready to begin" kept as the stage line |
| 11 | Opportunity card: "PENDING" badge; title repeated as subtitle | Badge `pages/business/BusinessProposals.tsx:176-180`, `StatusBadge` `:241-260` (uppercase tracked, raw status); title and summary `:183-190`; "Review" + ArrowRight `:195-200` | Badge **real**; the repeat is **demo** data (title "Assemble a bookshelf", summary "Assemble a 6 ft bookshelf", `scenarios.ts:56,65`) | Map `PENDING` to "New request" in sentence case; hide the summary when it repeats the title; drop the arrow |
| 12 | "SMS notifications are coming soon." | `features/notifications/EmailOnlyUpdatesNotice.tsx:7` (customer) and `:46` (business) | **Real** (intended copy) | Cut the second sentence: "We'll email you task and account updates. Check that your email address is correct." |
| 13 | "No reviews yet" on the quote card | `features/businessReviews/ReviewRating.tsx:20-33` (rating null); also `BusinessReviewList.tsx:524` | **Real** | On the quote card (summary variant) render nothing when there are no reviews; keep the empty state on the reviews page |
| 14 | DemoPay is not checkout | `features/demo/DemoPay.tsx:38` ("Demo payment: pay $96.75 (nothing is charged)"), `:47` ("Payment complete (demo)") | **Demo** by design | None in product. Landing rebuilds from `CheckoutPriceSummary.tsx` and `CheckoutPaymentMethods.tsx:93` ("Pay $X") |
| 15 | Price details toggle differs; labels change between screens | Quote card summary has `flex` (`DraftDetail.tsx:2046`), which removes the native marker; pay page keeps it (`CheckoutPriceSummary.tsx:22`). "Quote before tax" (`customerFinancialPresentation.ts:15`) vs "Quote total before tax confirmation" (`CheckoutPriceSummary.tsx:10,27`) | **Real** | One shared summary with a chevron; one label for the pre-tax total ("Quote before tax") on both screens |
| 16 | Long empty chat gap on mobile intake | Intake layout (composer docked at the bottom) | **Real** layout, not a bug | Use the crops for the landing; consider starting the transcript at the top on short conversations |
| 17 | Quote card has two "Available"s | Date label `DraftDetail.tsx:2072-2074` and status `QuoteStatus` `:2354` | **Real** (copy) | Label the date "Timing" (already used for attached quotes at `:2073`) |
| 18 | Quote card drops the daypart | `DraftDetail.tsx:1872-1876` calls `formatQuoteWindow` without `proposedTimePreference`; the pay page and task page show "· morning" | **Real** (minor) | Use `formatProviderWindow(start, end, quote.proposedTimePreference)` as `QuotePayment.tsx:1255` does |
| 19 | Quote expires after the service date ("Expires Nov 28" for a Nov 27 job) | `customerBackend.ts:79` (`expiresAt: now + 5 days`), while the service date is now + 4 | **Demo** | Expire the demo quote 2 days after creation, as `businessBackend.ts:70` already does |
| 20 | Middle-dot meta in product strings | `TaskDetail.tsx:646` (" · morning"), `scheduling/requestedSchedule.ts:56`; demo label `businessBackend.ts:88` | **Real** (tell SD4d) | Join with a comma |

## Open questions
1. **Violet buttons inside illustrations.** If the three step frames sit side by side at 1440, the page shows the hero primary plus a violet Send (step 1) and a violet "Choose" (step 2): three violet buttons on one screen, against the one-primary rule. Options: (a) render illustration buttons in the secondary style, (b) stack the steps so one shows per screen (Airtasker), (c) accept it because the crops are `inert` pictures of the product. My lean is (b) on desktop with (a) as the fallback.
2. **Years in dates.** The product prints "Nov 27, 2026"; the specimens drop the year so the landing doesn't date. OK for landing only?
3. **"Confirmed at checkout"** replaces "Not confirmed here" for the sales tax line, and a bold total row was added. Both need Martin's OK before the product copies them. Should the phone value shorten to "At checkout"?
4. **The proof photo** (`public/demo/proof-bookshelf.webp`): is it a real photo or generated? It needs an [[Approved Assets]] entry before it goes on the landing page. The specimen's alt text says "Demo photo".
5. **Step 3 crop:** which one, "Scheduled" (appointment) or "Proof ready" (photo)? The copy deck's line mentions both; the proof crop carries more trust.
6. **Business links in the quote header** ("Business details", "Message") are 32px tall in the specimen; the product needs 44px hit areas there.
7. **Bug #4** needs a review/released field on the business proposal response; the frontend can't tell the two states apart except through the free-text `paymentStatusLabel`.

Related: [[Product States]] · [[Landing Page]] · [[Landing Copy Deck]] · [[Landing References]] · [[Quality Scorecard]]
