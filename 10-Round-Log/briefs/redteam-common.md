# HustleXP landing: hard red team (common brief)

Sebastian, the founder, looked at the round 3 landing page that our own pipeline scored 22/22 ("10/10") and said: "I see the vibe but not even close to the reference board UI level. We don't have Airtasker-style heroes with product UI, or a live product UI demo showcasing talking to our AI task intake. This is a 4/10 at best." He is right, and the pipeline failed to see it. Your job is a hard, honest red team. Be brutal and specific. No softening, no "overall strong". Assume nothing in our process is trustworthy, including our own scorecard and design rules.

Hard rules: read-only. Do NOT modify any git repo, the vault, or any existing file. Do not publish or spend money. Write only your report file.

## What to look at
- The page: `/home/claude/vault-new/09-Prototypes/north-star/r3/index.html` (serve the vault into Playwright via request routing like `/home/claude/north-star/work-r3/` or `work-a/vault_route.py`; a local http.server may be refused). Screenshots: `r3/full-1440.webp`, `r3/full-390.webp`, `r3/first-390.webp`. Capture more yourself (1440, 390, the hero animation).
- **Sebastian's reference board** (the bar he means): `/home/claude/vault-new/05-References/external/` (Airtasker become-a-tasker and trust-and-safety, DoorDash hero and Dasher split, Uber ride form and service cards, Moov menu, Flowform bento, dark Webflow bento, Pinverst footer) and `05-References/Reference-Board.md`.
- Section references: `05-References/Landing-References.md` and `05-References/landing/` (Airtasker how-it-works phone screens, Mercury, Ramp, Stripe, Linear, Wise, Thumbtack, Uber, Square, Apple, etc.).
- Our rules: `DESIGN.md`, `01-Principles/` (Brand-from-the-Mark, Taste-Principles, AI-Slop-Tells, Quality-Scorecard, Voice-in-UI), `02-Tokens/`, `03-Components/Landing-Kit.md`, `04-Surfaces/Landing-Page.md`, `04-Surfaces/Landing-Copy-Deck.md`, `05-References/Product-States-v3.md`.
- The real product (read-only): `/home/claude/wt-states` (Vite/React; the V4 AI chat intake lives under `src/` — search for V4Intake, conversation, intake; the /demo routes simulate the whole flow). Product facts: a customer describes a job in plain words, HustleXP's AI intake asks follow-up questions and structures it into a request card; verified local businesses (all insured) quote; HustleXP Ops reviews every quote; the customer approves and pays at checkout; the business does the work and sends proof photos; the customer confirms. Businesses only, Eastside Seattle.

Write your report (markdown, concise but complete, with file paths of any captures you made) to the path given in your task. End it with your single most important recommendation.
