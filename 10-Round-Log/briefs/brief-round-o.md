# HustleXP landing: round O

The founder gave round N **8.5/10**.

**Read first:** `/home/claude/vault-new/00-Start/Keep-Register.md` (binding) and `Round-Protocol.md`.

**Source:** round N fix pass at `/home/claude/vault-new/09-Prototypes/north-star-v2/n/` and `/home/claude/north-star/work-full-n/`. Copy to `work-full-o/` and build to `north-star-v2/o/`. Load `anthropic-skills:frontend-design`.

## The founder's words
- Nextdoor is still "the least premium" section, even after he picked variant B.
- "Take out the How it works section, you can just include that in the AI demo, so it's a full interactive demo. We don't want to bloat the homepage too much, should feel clean, simple yet modern."
- He accepted three suggestions:
  - **O1:** put the trust icons in the trust section, replacing the old shield, so Nextdoor drops its repeated promise row.
  - **O2:** make "Recommended on Nextdoor" a real link. He hasn't sent the URL yet, so keep `NEXTDOOR_URL` empty and plain.
  - **O4:** a blind judge (already running on round N).
- Header: he skipped the pick, so variant B (status line) is now the only header. Remove variant A from source and switch.

## 1. One full interactive demo in the hero, with How it works removed
Remove the How it works section entirely. Fold its three steps into the hero demo card, so the one card tells the whole story.

**Stages.** The card moves through four stages:
1. **Describe:** the chat, as now.
2. **Quote:** the quote arrives, "Quote reviewed" lands, and "Quote chosen" lands.
3. **Scheduled:** the appointment is set, with the time.
4. **Done:** proof photos sent, then "Confirm complete".

Reuse How it works' existing product pieces (tracker, proof photo, stage bar, the 01/02/03 language) and its copy-deck strings. Header B's status follows the stages: Draft, Quoted, Chosen, Scheduled, Done. Pick the clearest labels from the deck and product; list any new strings.

**Interactivity.** A compact stepper of 3–4 steps lets the visitor jump to any stage: click or keyboard, with `aria-current`. The demo also auto-advances, as now, and stops auto-advancing as soon as the visitor interacts. The hero chips still switch scenario, and each scenario runs all stages. "Replay the demo" restarts from Describe.

**Card behaviour:**
- The card must not jump in height between stages. Size it to the tallest stage, or animate height with a Motion spring at bounce 0.
- It stays one material: dashboard texture, mark colors on wins.

**Stays the same:** the gutter video, the headline, the input and the chips. The hero layout must still read clean. If the stepper crowds the card, put it as a slim segmented row in the card's top strip next to the status.

**Phone:** test carefully, since the card must stay readable at 390.

**Nav and links:** fix any link or anchor that pointed to the removed section, including "Try the demo", footer links and the deck. The "How it works" footer link should become "Demo", pointing to the hero demo anchor.

## 2. O1: trust icons in the trust section
Replace the trust section's old shield (and any other old icon) with the round N icon set: insured, quote reviewed, see the price first. Use the pixel-tuned symbols at the sizes needed. Leave everything else in the trust section unchanged.

## 3. Nextdoor: two variants (the founder picks)
Drop variant A from round N completely; it's gone.
- **Variant B-refined:** B's two cards, without the promise row (O1 moved that to trust). Make it the most enterprise version you can:
  - quieter chrome;
  - stronger typographic hierarchy for the quote;
  - the source icon line;
  - dates;
  - a section heading that states the fact plainly.
- **Variant M, merged.** No separate Nextdoor section. The trust section gains one compact proof row at its foot: the source icon, "29 recommendations on Nextdoor", and one short verbatim quote line with name and neighbourhood. Choose the best short excerpt that's verbatim, with "…" cuts allowed. The page gets one section shorter.

The switch toggles B-refined and M. The preview default is **M**, because the founder keeps pushing for a cleaner, shorter page and Nextdoor alone keeps scoring least premium. The production build bakes in M for now.

## 4. Switch
Global Before/After (Before shows round N exactly, at B/B). In After, a Nextdoor toggle (B-refined / Merged). The header toggle is removed. Same placement rules as before, and hidden under `?poster`.

## Locked (must stay pixel-identical to round N)
Nav, services, the montage and its stills, business, FAQ, footer, and the hero outside the demo card. The trust section changes only in its icons, and under M it also gains the proof row. Run `regress.py compare n2` and explain every diff.

## Check and deliver
1. **Side-by-sides,** saved in `work-full-o/side/`: round N | O for the hero at all stages, at 1440 and 390. Also trust, and both Nextdoor variants.
2. **Hygiene,** at 5 widths and both Nextdoor variants: scanner, contrast, 44px, focus (stepper included), reduced motion, overflow, collide, console and weight. Under reduced motion the stepper still works, and stages switch without animation.
3. **Before view:** Before equals round N at 0%.
4. **Baseline capture:** `regress.py capture o`, default variant.
5. **Report,** concise: what changed and how the page length changed at 1440 and 390, plus any new strings.

**Hard rules:** no git, no publishing, no spending. Write only in `work-full-o/`, `north-star-v2/o/`, `tools/baseline/o/` and the compare tool's output.
