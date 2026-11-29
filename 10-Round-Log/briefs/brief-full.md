# HustleXP landing: full page build (north-star mode), round A

A blind reviewer compared three concepts against the founder's reference board and picked **V (violet field)** as the base, with parts of D and P. You build the full landing page. The target is board parity: a stranger, shown our first screens next to Airtasker, DoorDash and Uber at full resolution, must not pick ours as the weakest. The founder's last rating of our work was 4/10; the concepts reached about 6.

Hard rules: do NOT modify any git repo, push, publish or spend money. Write only in `/home/claude/vault-new/09-Prototypes/north-star-v2/a/` (deliverables) and `/home/claude/north-star/work-full/` (working files). Don't edit any existing vault file. Serve files into Playwright via request routing (see `/home/claude/north-star/work-a/vault_route.py`); a local http.server may be refused.

## Read first
1. `/home/claude/vault-new/09-Prototypes/concepts/Concept-Review.md` and its sheets (`concepts-vs-board-1440.webp`, `-390.webp`): the verdict and the ranked changes. **Every ranked change applies.**
2. The three concepts: `09-Prototypes/concepts/v/index.html` (your base), `d/index.html` (its business section, as is, and its 390 hero layout), `p/index.html` (its How it works bento as a structure). Their working folders: `/home/claude/north-star/work-v/`, `work-d/`, `work-p/`.
3. `/home/claude/north-star/rules-ns.md` and `/home/claude/vault-new/01-Principles/North-Star-Mode.md` (rules and the E1–E8 scorecard with caps).
4. **The board** at full size: `/home/claude/vault-new/05-References/external/`. Each section below names its target; open it before building that section.
5. The red team reports: `/home/claude/north-star/redteam/design-director.md`, `product-story.md`.
6. Copy: `04-Surfaces/Landing-Copy-Deck.md` (FAQ answers, footer, trust lines, service list, etc.). Product strings: `/home/claude/wt-states` (read-only).
Load the `anthropic-skills:frontend-design` skill.

## The page, section by section (each a different composition)
1. **Hero** (targets: airtasker-become-tasker, doordash-home-address-hero, uber-home-ride-form). V's full-bleed violet field and 106px headline, with the reviewer's changes:
   - The right side calmer: the homeowner photo about 560px wide with her face uncovered; the chat panel about 340×480; **one floating state at a time**, crossfading through the sequence; consider white or light cards with dark text for the floating states, as Airtasker does (test both; pick what looks better next to the board).
   - **The input is the visible action:** a 56px white input pill under the subhead, wired to the same take-over/submit path (sessionStorage `hx-intake-draft` → /get-help), with a placeholder like the product's ("Tell us what needs doing…"). The hint that you can type your own job must be visible. On 390 it sits directly under the subhead, in the first screen.
   - Three example chips max; the Eastside line placed cleanly; nothing hangs past the hero leaving dead black.
   - **390:** D's layout: full-bleed photo behind a 56–60px headline, the chat card overlapping its lower third, states crossfading instead of stacking.
   - Fix the demo timing bug: no step is ticked and no count advances until the reply that justifies it appears; the panel title updates when the summary fills in.
2. **Trust** (target: airtasker-trust-safety). V's section 2, with one 64–72px head ("Every quote reviewed") and the other two promises as 24px titles with 18px body.
3. **Services** (targets: uber-explore-service-cards, Thumbtack's services in `05-References/landing/`): the 12 services from the copy deck, the six 3D characters large and lit (`assets/characters/`), each tile starting a pre-filled request (`/get-help?service=<slug>`), the area line in the heading. Not equal dark boxes: give it scale and light.
4. **How it works** (targets: pin7-webflow-agency-dark-bento, flowform-studio-bento): P's bento structure with **photos in at least two tiles** (e.g. the proof photo, the driveway handoff), product card text 15px or more, the quote tile on violet as the crossbar, and the bookshelf job running through it. Readable at 390 (stack, no tiny type).
5. **The work** (target: ref-media-square, Apple band in `05-References/landing/`): the montage full-bleed or framed large, heading per the copy deck, play/pause.
6. **For businesses**: D's section as is (violet split, owner photo, real business opportunity card).
7. **FAQ** (target: ref-faq-ramp): five questions from the copy deck, plain, generous.
8. **Footer** (target: pinverst-illustrated-footer-frame): the night-sky strip in a framed card, **fading into the link block** (no hard seam; use a real image edge, not a CSS gradient overlay, e.g. extend the strip's bottom into the card colour in a processed copy of the poster, or a short mask on the video), links and the legal row from the copy deck.

Global: body text 18px for marketing copy; section heads 56–72px; people at scale in at least three sections; one solid violet button per screen (on violet fields the primary is white); the still-banned list in rules-ns.md; WCAG AA on rendered pixels; 44px targets; 2px #B69CFF focus (white on violet fields); reduced motion shows final states; no horizontal scroll at 390–1440.

## Work loop
Build section by section. After each section, screenshot it at 1440 and 390 and put it next to its board target at the same width and full resolution; if a stranger would pick ours as weaker, iterate before moving on. Then three passes on the whole page (rhythm between sections, colour balance top to bottom, the dusk-to-night arc ending in the footer). Scanner (`node /home/claude/scan/avoid-ai-design/scripts/detect.mjs`), contrast, keyboard, reduced motion.

## Deliver
`/home/claude/vault-new/09-Prototypes/north-star-v2/a/`: `index.html`, `full-1440.webp`, `first-1440.webp` (1440×900, demo mid-sequence), `first-390.webp` (390×844 at 2x), `full-390.webp`, plus any processed image the page needs (webp, under 300 KB each, at most 3). Nothing else.
Report: what you built per section and its board target, honest E1–E8 with the weakest section, NEW COPY, and what you'd still change.
