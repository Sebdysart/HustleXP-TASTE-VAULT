# App-14: rows that read like an app (2026-12-10)

**Founder** (four screenshots: the request feed time and explainer, "STEP 5 OF 5", the job and price rows, and the timeline/job details): "all of these look bad find references to fix them propose them first and show me screens shots". Reference screens were shown via image search, then: "yep now execute everything using the references".

**Diagnosis:** monospace on times, steps and counts; uppercase spaced labels; long grey values right-aligned; two-line grey summaries. It read like a spreadsheet or a console.

| Problem | Reference | Fix |
|---|---|---|
| Feed time and explainer | Apple Wallet / Apple Cash transaction list | "Quote ready" as the main line, "Business 236405 · 10:58 AM" below in regular grey, and a "✓ Checked by HustleXP" line. Normal font. |
| "STEP 5 OF 5" | Uber Eats order tracking | No step counter. The bar and stage name stay, with the stage's one useful fact on the right ("Arrives ~1:20 PM", "Proof sent 2:14 PM", "Confirmed 2:17 PM"; blank when scheduled, to avoid repeating the date). |
| Job and price rows | Apple Pay sheet | The job is a header block (bold work, grey detail, and a date chip with a calendar icon). Price uses short rows with "Platform fee · first job free", then a bold Total under a rule. Refunded shows −$132.12. |
| Timeline and job details | Airbnb trip details | The latest update is one row (dot, title, time on the right). "See all N updates" is a text link that expands earlier updates only, which removes the duplicate. Job details are icon rows (work, address, $ paid), and Get help is an icon row. |

**Global:** monospace only for the completion code and the Dynamic Island. Times, the map chip and the Valid-until chip now use Manrope.

**New icons:** pin, receipt, work (with stock fallbacks).

**Switch:** Row polish on (App-14) / off (App-13).

**Checks:**
- request feed opened;
- proposal job and price;
- task proof, with the timeline closed and open, and job details;
- task scheduled, off, and refunded;
- no console errors.
