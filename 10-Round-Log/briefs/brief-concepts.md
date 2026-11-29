# HustleXP landing: hero concepts (from scratch)

The founder rated our last landing page 4/10 against his reference board. You are one of three designers making a **hero + one more section** concept, from scratch, at a level that can sit next to Airtasker, DoorDash and Uber. A blind reviewer will compare all three against the board at full resolution and pick one to become the full page.

Hard rules: do NOT modify any git repo, push, publish or spend money. Write only in your vault folder (given in your task) and your work folder `/home/claude/north-star/work-<id>/`. Don't edit existing vault files. A local http.server may be refused; serve files into Playwright via request routing (see `/home/claude/north-star/work-a/vault_route.py`).

## Read first
1. `/home/claude/north-star/rules-ns.md`: what's allowed now (violet fields, floating cards with elevation, one scripted AI demo, display type, people at scale) and what's still banned.
2. `/home/claude/vault-new/01-Principles/North-Star-Mode.md`: the Excellence Scorecard (E1–E8) you'll be judged on, and its caps.
3. **The board**, at full size, before you design: `/home/claude/vault-new/05-References/external/` (airtasker-become-tasker, airtasker-trust-safety, doordash-home-address-hero, doordash-dasher-safety-split, uber-home-ride-form, uber-explore-service-cards, flowform-studio-bento, pin7-webflow-agency-dark-bento, pinverst-illustrated-footer-frame). Write a short "richness inventory" for your target shots first (layers, % colour field, display type size, people scale, UI fidelity) and beat it.
4. **The AI intake demo** already built: `/home/claude/vault-new/09-Prototypes/ai-demo/index.html` (+ its screenshots). Your hero must contain it (copy its markup, CSS and JS; adapt the composition, scale and placement; keep its script, pacing, pause/replay, reduced-motion final frame and composer behaviour). Improve it if you can make it more convincing.
5. The red team reports: `/home/claude/north-star/redteam/design-director.md`, `product-story.md`.
6. Copy: `/home/claude/vault-new/04-Surfaces/Landing-Copy-Deck.md` (headline "Your to-do list, handled." is locked; you may propose an alternative as NEW COPY). Brand: `01-Principles/Brand-from-the-Mark.md` (violet `#7C3AED`, the mark's deep `#3701E1`, lavender `#B69CFF` for focus/active, canvas `#07060B`; mark at `assets/hustlexp-mark.png`, Manrope at `assets/fonts/manrope-variable.ttf`).
Load the `anthropic-skills:frontend-design` skill.

## Approved assets you may use (relative to the vault root)
- `assets/generated/scene-homeowner-phone-v1-3x4.webp` (homeowner on her phone in the kitchen, a provider working behind her: the demo photo)
- `assets/round-4/C/r4-C-business-owner-phone-v2.webp` (business owner in his workshop on his phone: for businesses)
- `assets/round-4/B/r4-B-hero-cleaner-v1.webp`, `assets/round-4/B/r4-B-hero-painter-v1.webp` (dusk work photos)
- `assets/generated/scene-driveway-handoff-v1-16x9.webp` (provider and homeowner with a clipboard, overcast)
- `assets/characters/*.webp` (3D trade characters), `09-Prototypes/product-states-v3/proof-bookshelf.webp` (proof photo)
- Videos: `assets/footer-montage/footer-montage-v6.*`, `assets/footer-night/night-sky-4x1.*`
Generated people: never named, captioned, rated or presented as real providers or customers.

## Deliver
`index.html` (nav + hero + your one extra section, responsive, designed at 1440 and 390), `concept-1440.webp` (first ~1800px at 1440), `concept-390.webp` (390×844 first screen at 2x mid-demo), `concept-390-full.webp` (390 full). Nothing else in the vault folder.
Work loop: build → screenshot → put next to your target board shots at the same width and full resolution → be honest about which looks better → iterate at least three times. Run the scanner (`node /home/claude/scan/avoid-ai-design/scripts/detect.mjs <file>`) and fix real tells. Check contrast on rendered pixels and reduced motion.
Report: your concept in two sentences, the richness inventory vs the board, your honest E1–E8 self-score, NEW COPY, and what would make it better.
