---
tags: [hustlexp, design, copy, landing]
---
# Landing Copy Deck

Every word on the landing page, in one place, with where each claim comes from. Builders use these strings exactly. A line marked **[confirm]** needs Sebastian's OK before it ships; **[NEED]** means the fact is missing.

**Voice:** confident and established, never hedged or "small company" (Sebastian, 2026-11-22). Plain words a neighbor would use. US spelling (Sebastian, 2026-11-24). One punchy line (the headline); everything else plain and specific. See [[Voice in UI]].

**What the product actually does** (source for every claim):
1. You describe the job in plain English; the intake chat turns it into a structured request.
2. Verified local businesses quote it (scope, time, price). Pilot businesses must show proof of insurance, and HustleXP's Ops team approves every quote before a customer sees it.
3. You approve a quote, then pay at checkout. The quote shows "Quote before tax", the "HustleXP platform fee" and the "Quote total" first.
4. The business does the work; you see the appointment, progress and proof photos, then confirm completion. Support handles problems.

Sources: `src/lib/copy.ts` (faqs), the quote UI strings, the /demo flow, and Sebastian's pilot decisions.

## Hero
- **Headline (locked, current):** "Your to-do list, handled." One colour; the violet "handled." goes.
  - Option B: "Get it done by a local business." Plainer; names who does the work.
  - Option C: "Local help, quoted before you book." Leads with the main fear (surprise price).
- **Promise (locked, current):** "Describe what needs doing. Review a local business's quote before choosing and paying."
- **Primary button:** "Describe your task" → /get-help. **The same label everywhere** that leads to /get-help: nav button, hero, footer link (Sebastian, 2026-11-24; replaces "Post a task" and "Get a task done").
- **Text link:** "See how it works" → the how-it-works section, or "Try the demo" → /demo (pick one; the demo is the stronger proof)
- **Service area line [confirmed 2026-11-24]:** "Serving the Eastside: Redmond, Bellevue, Kirkland, Sammamish and Issaquah." Use this one line in the hero composer, the footer and the FAQ. [updated 2026-11-24: dropped under the Services heading, where it repeated the hero]
- Remove the eyebrow "Local help, structured."
- **Under the composer [2026-11-24]:** "Nothing is booked until you approve it." (only here on the page, besides the FAQ answer)
- **Example card line [2026-11-24]:** "HustleXP turns what you write into a clear request a local business can quote." Sits with the example request card in the hero (the strike); replaces "Here's the work in your request.", which is the intake's line for the visitor's own words.

## Trust line (three items, directly under the hero)
| Title | Line | Claim source |
|---|---|---|
| See the price first | Each quote shows the scope, the time and the price, HustleXP platform fee included, before you choose. [updated 2026-11-24: "full" removed, since sales tax is confirmed at checkout] | The quote card ("Quote before tax", platform fee row) |
| Insured businesses | Every business on HustleXP shows proof of insurance. [retitled 2026-11-24, Sebastian; insurance proof confirmed for every business] | Insurance rule |
| Every quote reviewed | HustleXP reviews each quote before you see it. [new title 2026-11-24, Sebastian: replaces "Pay after you approve"; "Nothing is booked until you approve it." stays under the composer] | Every quote approved by Ops |

Don't use: "background-checked", "guaranteed", "money-back", ratings, "top-rated", any number of businesses or jobs. **[NEED]** a written policy before any guarantee language.

## Services
- **Heading:** "What can we help you with?" (the same question as intake)
- **Items [confirmed 2026-11-24]:** lawn care, yard cleanup, gutter cleaning, house cleaning, moving help, furniture assembly, TV and fixture mounting, interior painting, drywall repair, flooring, finish carpentry, handyman jobs, car detailing.
  - Use only categories that are payable in production (22 as of 2026-11-19).
  - Mechanical repair is withdrawn; caretaking of people or animals is out.
- Each item starts a request: "Get a quote" is the card action, or the whole card is the link.

## How it works (adapted from the current section, which is good)
- **Section heading [added 2026-11-24]:** "How it works". Plain, and the same words as the hero's "See how it works" link.

| Step | Title | Line | Illustration ([[Product States]]) |
|---|---|---|---|
| 1 | Tell us what needs doing | Describe it the way you'd text a neighbor. Follow-up questions fill in what a business needs to quote it. [updated 2026-11-24: "clear request" moved to the hero card line] | The intake with an example request, and the request summary card |
| 2 | Approve the quote | A local business sends its quote. You choose. [updated 2026-11-24, Sebastian: scope/time/price detail lives in trust promise 1] | The quote card with its price breakdown |
| 3 | Follow it to done | See the appointment, progress and proof photos, then confirm the work is complete. | Job status / proof ready to review |

- **Secondary action:** "Try the demo". It's a pretend job you can click through without signing in.
- Example requests to rotate in step 1 (current strings, keep): "Assemble my IKEA dresser this Saturday afternoon" · "Trim the bushes and clean up my backyard this weekend" · "Move my couch upstairs tomorrow afternoon".

## The work (montage section)
- **Heading [decided 2026-11-24, Sebastian's override]:** "Real jobs, done by local businesses." The clips are generated; Sebastian chose this line knowing that. Still no names, captions, quotes or ratings on any person in the montage. Fallback if it's ever reconsidered: "Yard work, painting, moving, mounting and more."
- No caption, names or claims next to the footage. The people are generated, so nothing may suggest they're HustleXP providers or customers.

## For businesses
- **Heading:** "Run a service business on the Eastside?"
- **Line [confirmed 2026-11-24]:** "Get requests that arrive already scoped, send your quote, and take payment at checkout."
- **Button (secondary):** "Register your business" → /business/signup
- Businesses only, never solo gig workers.

## FAQ (rewritten from `copy.ts`; keep it to five)
1. **What can I ask for?** Home and yard jobs from local businesses: lawn care, yard cleanup, gutter cleaning, cleaning, moving help, assembly, mounting, painting, small repairs and more. Describe it, and if it's something we don't offer yet, the intake tells you.
2. **How soon can someone come?** Each business proposes a time in its quote. Nothing is booked until you approve it.
3. **What does it cost?** The business sets its price. HustleXP adds a platform fee, shown on the quote before you pay. [decided 2026-11-24: don't state the percentage]
4. **What if something goes wrong?** Contact support from your task. We review it with you and the business, including cancellation and refunds where they apply.
5. **How do businesses get paid?** Customers pay at checkout after approving a quote; payment goes to the business through its payment account. (Replaces "How do workers get paid?" We recruit businesses, not workers.)

## Words to use and avoid
| Use | Avoid |
|---|---|
| local business, quote, approve, task or job | worker, gig, hustler (customer side), "match", "dispatch", "valid reservation" |
| HustleXP platform fee | payout (customer side), service fee, commission |
| Describe your task, Get a quote, Try the demo | Get started, Learn more, Submit |

Related: [[Landing Page]] · [[Voice in UI]] · [[Product States]]

## Decisions 2026-11-24 (afternoon, Sebastian)
- **First-job offer:** "No HustleXP platform fee on your first job." Near the hero input and in the cost FAQ. Martin must make checkout waive the fee on a customer's first job before this ships.
- **Fee stated:** the HustleXP platform fee is 7.5%, and the page may say so ("HustleXP adds a 7.5% platform fee, shown on the quote before you pay."). This supersedes the earlier "don't state the percentage" decision.
- **People band heading:** keep "Real jobs, done by local businesses." with the generated photos (Sebastian's call, reconfirmed).
- **Imagery:** stays generated; no spending on new generation.
- **3D characters:** keep as they are, including the purple uniforms.
- **Display typeface:** add one for headlines (options being prepared); Manrope stays for UI and body.
- **Proof:** Nextdoor recommendations from real neighbors, from Sebastian's screenshots, first name + neighborhood. Never the self-posted one (Nov 19), never invented.
- **Display typeface (decided 2026-11-24, evening):** Archivo, for the H1, section heads and wordmark only. Manrope stays for UI and body.
- **Live video (2026-11-24, evening):** the hero and the people band use the approved montage clips as muted looping video; the drill clip's blurred label is intentional and approved.
- **AI orb:** the demo shows the product's animated orb (IntakeOrb) as HustleXP's identity in the chat.
- 2026-11-24: gutter cleaning is a live service (founder)
- 2026-11-24: founder confirmed the Nextdoor reviewers (Julie F., Dennis W.) have no connection to the team.

## Launch video (v2, 2026-12-01)
Approved lines reused as-is: the headline; "A local business sends its quote. You choose." (Step 2, locked); the three trust titles; "Businesses and prices are illustrative."; "Describe your task" + hustlexp.app; the service area line.
**[proposed]** captions written for the video, waiting on Sebastian: "Describe it." · "Answer a question or two." · "Ready for a quote." · "Approve it." (V1 form: left unanswered; S5 asks for 1–3 words per beat, so these get shorter in V1)

## Launch video (v3, round V1 build, 2026-12-02)
**[proposed]** captions, 1–3 words per beat (S5), replacing the v2 proposals above: "Describe it." · "Answer a question." · "Ready for quotes." · "HustleXP Business" (eyebrow) + "Request in." "Quote out." · "Approve it." · "Proof, then done."
- "Answer a question." rather than "Answer one question.": the intake may ask more than one.
- "Proof, then done." matches the app: the customer reviews the proof, then shares the completion code that confirms completion.
- Unchanged and approved: the headline, Step 2 line (scene C), the three trust titles, "Businesses and prices are illustrative.", "Describe your task" + hustlexp.app, the service area line.

## Lift to pay design preview (round Pay-1, 2026-12-08) — proposed
New strings, all proposed until Sebastian approves: "Pay for your quote", "Lift to pay", "Release to pay", "Paying Redmond gutter business…", "Done", "Design preview", receipt rows "Amount", "Card", "Work date". Card row "Card ···· 4242". Reused from the app: "Total to pay", "Service quote", "WA sales tax" ("Included in fee"), "Payment confirmed", "Payment is confirmed. Your task is ready." Reused approved: "HustleXP platform fee", "Businesses and prices are illustrative.", "Describe your task" + hustlexp.app.

## Customer onboarding design preview (round Onb-1, 2026-12-09) — proposed
New strings, all proposed until Sebastian approves: "Your to-do list, handled.", "Use an example number", "Use the example code", "Use an example", "Verifying…", "Tell us what needs doing", "Describe it the way you'd text a neighbor.", chips "As soon as possible" / "This week" / "I'm flexible", "Lift to send request", "Release to send", "Sending your request to local businesses", "Request sent", "Ready for quotes.", "Reviewed before you see them", "Nothing is booked until you approve it.", "Local businesses quote it", "That's the flow", "Start again". Reused from the app: "Create your account", "Continue with email", "Continue with phone", "Enter your U.S. phone number.", "Send verification code", "Six-digit code", "Verify code", "When do you need help?", "Review request", placeholder "For example, deep clean my apartment this weekend". Reused approved: "Describe your task", "Businesses and requests are illustrative." pattern.

## Customer onboarding Onb-2 (2026-12-09) — proposed
New strings, all proposed: example requests "Clean the gutters on my two-story house", "Assemble a dresser that came flat-packed", "Mount a 65-inch TV above the fireplace", "Move a couch up to the second floor"; "Tap one to try it", "Your request", "Add photos", "Optional. They help businesses see the job.", "Use example photos", "Example", "Skip for now", "Service address" (title), "Where's the job?", "Street, city or ZIP", "Use an example address", "Use this address", "Save your request", "Create an account to send it.", "Photos · 2 added", "None", "Not added". Onb-1 proposed strings carried over unchanged.

## Customer onboarding Onb-3 (2026-12-09) — proposed
New strings, all proposed: example chips "Assemble a dresser", "Move a couch", "Deep clean", "Yard cleanup", "Paint a room"; example requests "Deep clean my two-bedroom apartment", "Rake and bag the leaves in my backyard", "Paint the walls in my living room"; step labels "When", "Photos", "Address", "Account"; "Your phone number", "Enter the code", "Six-digit code sent to (425) 555-1234", "Skipped", "Verified". Onb-1 and Onb-2 proposed strings carried over.

## /get-help revamp gh-1 (2026-12-16) — proposed
New strings, all proposed until Sebastian approves: "Add photos"; example fills "Fix a leaky kitchen faucet", "Deep clean my two-bedroom apartment before guests arrive" (plus Onb-2's gutter and TV fills); "Serving the Eastside" (chip label); "Pick everything you need. You can choose more than one."; "Not offered yet:"; "Nothing selected yet"; "Add N services"; "Tell us about the job: what, where and when"; "<Group> added: <services>."; "Prefer to text?"; "Send a photo of the job to (425) 366-7639 and we’ll set up the request."; "Text a photo". Reused approved: headline "What can we help you with?" (founder kept), the hero promise, steps 1–3, trust titles and lines, first-job offer, "Nothing is booked until you approve it.", FAQ answers, "Businesses and prices are illustrative.". Live strings kept: the AI privacy line, "Find the help you need", "Browse services, then choose the work you need help with.", service and activity names.
- gh-2 (2026-12-16), proposed: "Scan to text from your phone"; "Coming soon"; "Send a photo of the job to (425) 366-7639." (second clause cut). Removed from /get-help: lead, "Nothing is booked until you approve it." (stays in FAQ), step lines, trust lines, services subline.
