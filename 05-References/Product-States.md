---
tags: [hustlexp, design, references]
---
# Product States

These are real UI states captured from the simulated demo (`/demo/customer` and `/demo/business` on `dev` @ `a0c8dc7`, captured 2026-11-23). The demo renders the real product pages against a fake backend, so every card here is production UI with pretend data (Alex Demo, Demo Assembly Co., the $90 bookshelf job). They are **references for landing-page illustrations**: the landing page rebuilds these states in code ("the product is the illustration"). Never ship these files as screenshots.

> **Use the content and layout, not the styling.** These states still carry tells that the landing page must not copy: uppercase violet labels, violet side bars, a sheen stripe on the primary button, an arrow glued to labels, triple-stated status, and "No reviews yet". Rebuild each one to [[DESIGN]] v3 (sentence-case labels, flat `#7C3AED` button, plain label, one status signal) and score it with [[Quality Scorecard]]. Fix the wrong dates and the leftover old-data text before showing any of them (see Issues seen).

How they were captured:
- Dark theme, Chrome, Python Playwright, reduced motion.
- The demo's top bar, guide row, "Simulated" story panel, amber "Demo" amount badges, "Demo photo" badge and guide highlight rings were hidden with CSS injected into the screenshot page only. No app source was changed.
- Full screens: a `*-390.webp` set (390×844 at 2x) and a `*-1440.webp` set were captured; both were removed 2026-11-24 to keep the vault under its 512-file limit. The crops below remain, and [[Product States v3]] supersedes these states.
- Crops: `*-crop.png`, taken from the 390 layout at 2x with about 24px padding. Content outside the component was hidden for the crop, so neighbouring text doesn't bleed in. Parent card borders and backgrounds stay.
- All files are in `05-References/product-states/`.

Demo step numbers are "step n of 19" for customers and "step n of 13" for businesses. In-demo paths are MemoryRouter paths: the browser URL stays `/demo/...`.

## Customer

| State | Route · step | Files | What it shows | Best landing section |
|---|---|---|---|---|
| Intake, task typed in | `/customer/request` · 1 Describe the job | `ps-customer-intake-390.webp`, `-crop.png` | The composer with "I need a flat-pack bookshelf put together in my living room." ready to send | Hero; how-it-works step 1 |
| Intake conversation | `/customer/request` · 1 (after the first Send) | `ps-customer-intake-conversation-*` | The customer's message and HustleXP's follow-up question ("How tall is the bookshelf…") | How-it-works step 1 |
| Structured request card | `/customer/request` · 1 (all messages sent) | `ps-customer-request-card-*` | "Assemble a 6 ft bookshelf": job details, materials, instructions, and Continue to details | **Hero**; how-it-works step 1 |
| Request review | `/customer/request` · 4 Review the request | `ps-customer-request-review-*` | Full summary: work requested, materials, instructions, and when & where | How-it-works step 1 |
| Submit request | `/customer/request` · 6 Submit the request | `ps-customer-request-submit-*` | Compact summary (work, when, where) with Submit request | How-it-works step 1 (secondary) |
| Request created | `/customer/request` · 7 Request created | `ps-customer-request-created-*` | "It's saved to your account…" with View your request, plus the email-only updates notice | Avoid (see issues) |
| Waiting for quotes | `/dashboard/drafts/:id` · 8 Waiting for proposals | `ps-customer-waiting-quotes-*` | Business proposals → "Waiting for proposals" | How-it-works step 2 |
| Quote card | `/dashboard/drafts/:id` · 9–10 (price details open) | `ps-customer-quote-card-*` | Demo Assembly Co. quote: **Quote before tax $96.75**; Service price $90.00 / HustleXP platform fee $6.75 / sales tax; availability, proposal note, and "Choose Demo Assembly Co. →" | **How-it-works step 2**; hero |
| Quote price breakdown | same as above | `ps-customer-quote-price-*` | Only the price strip: Quote before tax, breakdown, and availability | **Trust line** (upfront price, fee shown) |
| Quote chosen | `/dashboard/drafts/:id` · 11 Review and pay | `ps-customer-quote-selected-*` | "Selected — payment pending", pay-by deadline, and Review & pay → | How-it-works step 2 |
| Payment | `/dashboard/drafts/:id/quote` · 12 Pay | `ps-customer-payment-*` | Business, service date, **Quote total before tax confirmation $96.75**, and a price breakdown with the platform fee. Demo pay button | Trust line (only after a rebuild, see issues) |
| Payment complete | same path · 13 Payment complete | `ps-customer-payment-complete-*` | Green "Payment complete (demo)" with View your task | Avoid (demo-only screen) |
| Scheduled | `/dashboard/tasks/:id` · 14 The task is scheduled | `ps-customer-scheduled-*` | "Your task is scheduled", a 4-step tracker (Scheduled → In progress → Proof ready → Complete), "Waiting for work to begin" | How-it-works step 3 |
| Proof photos | `/dashboard/tasks/:id` · 16 Proof of the work | `ps-customer-proof-*` | "Review the completed work", "Demo Assembly Co. completed the agreed work.", and the proof photo | **How-it-works step 3**; trust line |
| Completion code | `/dashboard/tasks/:id` · 17 Your completion code | `ps-customer-completion-code-*` | "Satisfied with the work?" with completion code 246 810 | **Trust line** (you confirm before the job closes) |
| Completed | `/dashboard/tasks/:id` · 18 Task completed | `ps-customer-completed-*` | "Task completed", with all four tracker steps filled | How-it-works step 3 |

![[ps-customer-intake-crop.png]]
![[ps-customer-intake-conversation-crop.png]]
![[ps-customer-request-card-crop.png]]
![[ps-customer-request-review-crop.png]]
![[ps-customer-request-submit-crop.png]]
![[ps-customer-request-created-crop.png]]
![[ps-customer-waiting-quotes-crop.png]]
![[ps-customer-quote-card-crop.png]]
![[ps-customer-quote-price-crop.png]]
![[ps-customer-quote-selected-crop.png]]
![[ps-customer-payment-crop.png]]
![[ps-customer-payment-complete-crop.png]]
![[ps-customer-scheduled-crop.png]]
![[ps-customer-proof-crop.png]]
![[ps-customer-completion-code-crop.png]]
![[ps-customer-completed-crop.png]]

## Business

| State | Route · step | Files | What it shows | Best landing section |
|---|---|---|---|---|
| Incoming request | `/business/proposals` · 3 A new request | `ps-business-request-card-*` | Opportunity card: PENDING, "Assemble a bookshelf", Review → | **For businesses** |
| Sending a quote | `/business/proposals/:id` · 4 Read the request and quote | `ps-business-quote-*` | "Your quote" $90.00 with customer total and estimated payout (both "Pending"), and Submit proposal | For businesses (after a rebuild, see issues) |
| Quote sent | `/business/proposals/:id` · 5 HustleXP reviews your quote | `ps-business-quote-sent-*` | "Proposal sent" → "Waiting for customer" | For businesses |
| Scheduled job | `/business/tasks/:id` · 9 Start the work | `ps-business-scheduled-*` | "Ready to begin", ACCEPTED, tracker, and Start task | For businesses |
| In progress | `/business/tasks/:id` · 10 (after Start task) | `ps-business-in-progress-*` | "Work in progress", with the tracker on In progress | For businesses; how-it-works step 3 |
| Proof upload | `/business/tasks/:id` · 10 Do the work and send proof | `ps-business-proof-*` | "Submit completion proof" with finished-bookshelf.webp attached, and Submit proof | **For businesses** |
| Enter customer's code | `/business/tasks/:id` · 11 Enter the customer's code | `ps-business-confirm-code-*` | "Confirm completion" with the code entered | For businesses; trust line |
| Job complete | `/business/tasks/:id` · 12 Job complete | `ps-business-complete-*` | "Task complete" → "Completion confirmed". The 1440 shot also shows the $90.00 business amount | **For businesses** (get paid) |

![[ps-business-request-card-crop.png]]
![[ps-business-quote-crop.png]]
![[ps-business-quote-sent-crop.png]]
![[ps-business-scheduled-crop.png]]
![[ps-business-in-progress-crop.png]]
![[ps-business-proof-crop.png]]
![[ps-business-confirm-code-crop.png]]
![[ps-business-complete-crop.png]]

## Not captured
- **Customer "in progress".** The customer task page doesn't change while the business works (by design: "Your page doesn't change while they work"), so the capture matched "Scheduled" pixel for pixel and was dropped. Use `ps-business-in-progress` instead, or show the customer tracker with "In progress" lit (rebuilt in code).
- **"Accept and Continue".** This button isn't in the demo's quote flow. In the codebase it's the business agreement onboarding button (`BusinessAgreementOnboarding.tsx`). The customer accepts a quote with "Choose Demo Assembly Co. →" and then "Review & pay →" (see `ps-customer-quote-selected`).
- **"Quote total".** The customer screens say "Quote before tax" on the quote card and "Quote total before tax confirmation" on the pay page. "Quote total" by itself only appears as a business form label for itemized quotes.

## Issues seen
1. **Date mismatch on the quote.** The requested timing is Nov 27 (morning), but the quote says "Available Nov 26, 2026 · Matches your requested timing". The likely cause is that the demo's date-only `arrivalWindowStart` ("2026-11-27") is parsed as UTC midnight and then shown in Pacific time. Check whether the real API sends date-only strings too. If so, this is a production bug.
2. **"Completed Nov 23" is before the Nov 27 service date.** The demo completes the job "today". A landing rebuild should use one consistent date.
3. **Orphaned legacy copy on desktop.** In `ps-customer-quote-selected-1440`, "Work in your selected quote → Service scope was not recorded for this historical quote. Existing task and payment records remain available; a new scope cannot be inferred from the request." This is fallback text for old data, shown on a fresh quote.
4. **"Proposal sent" contradicts itself.** The card says "Your proposal is now with the customer", but its footer says "HustleXP is reviewing your quote". It also has an "Included activities: Waiting for the customer to confirm the activities for every service" box, which is unclear.
5. **The business quote can't show the money.** "Customer total: Pending" and "Estimated payout: Pending" appear with an amber "Sales tax … isn't resolved yet" warning. This is the weakest state for a "for businesses" illustration. Rebuild it with resolved numbers.
6. **Duplicate headings.** The business task page has two stacked "PAYMENT / Payment status" blocks (Business amount, then Total charged). The customer completed panel says "Task completed" twice (panel title and stage title).
7. **AI-template tells: eyebrow overuse.** Every block has an uppercase violet eyebrow plus a violet left bar ("CURRENT WORKFLOW", "CURRENT STATE", "ACTION AVAILABLE", "WHAT HAPPENS NEXT", "COMPLETION CONFIRMATION", "02"). Each panel also repeats its status three times: eyebrow, pill (SCHEDULED / ACCEPTED / COMPLETE) and the tracker.
8. **v3 rule conflicts.** Primary buttons have a diagonal sheen stripe (Choose, Review & pay, Submit proposal, Submit proof), and task-panel headers have a violet gradient glow. The Reference Board asks for flat `#7C3AED` with no effects, and pill buttons. Also, the intake buttons (Continue to details, Send) are a darker violet with a light border and a 10px radius, so they don't match the other primaries.
9. **The tracker's last step is misaligned.** "Complete" sits a few pixels higher than the other step labels, and its line sits higher too, on both the customer and business panels. On the business panel, "Current state" wraps to two lines under the active step.
10. **Status words differ between sides.** The customer sees "Scheduled → In progress → Proof ready → Complete". The business sees "Accepted → In progress → Proof sent → Complete" with the title "Ready to begin". Each is fine alone, but a landing page showing both sides should pick one set.
11. **Repeated title on the opportunity card.** It reads "Assemble a bookshelf" with the subtitle "Assemble a 6 ft bookshelf", and "PENDING" is a confusing badge for a brand-new request.
12. **The request-created card isn't landing-worthy.** "Updates are email-only for now… SMS notifications are coming soon." Don't use it.
13. **The payment screens are demo stand-ins.** `DemoPay.tsx` replaces the real checkout ("Demo payment: pay $96.75 (nothing is charged)", "Payment complete (demo)"). The breakdown inside uses the real `CheckoutPriceSummary` labels, but the page itself isn't production UI. Rebuild it from the real checkout, not from this capture.
14. **Price-details toggle styles differ.** The quote card's "View price details" has no disclosure marker when open, while the pay page's "▼ Price details" has one. The labels also change from "Quote before tax" to "Quote total before tax confirmation" between the two screens.
15. **Weak trust signal.** "No reviews yet" sits under the business name on the quote card. On a landing page it reads as a negative.
16. **Long chat gap on mobile.** With only one or two messages, the intake screen is mostly empty space above the composer, so the full 390 shots of the intake are weak. Use the crops.
