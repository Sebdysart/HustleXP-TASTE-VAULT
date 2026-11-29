# HustleXP landing: round N

Round M scored **8.5/10** with the founder (up from 7). Round M's changes stay.

**Read first:**
- the Keep Register: `/home/claude/vault-new/00-Start/Keep-Register.md`
- the Round Protocol: `/home/claude/vault-new/00-Start/Round-Protocol.md`

**This round unlocks only:**
- the Nextdoor section;
- the hero demo card's header;
- service titles and chips;
- the montage, for a second beat.

Every other section is locked and must come out pixel-identical (`regress.py`).

**Source:** round M's fix pass, `/home/claude/vault-new/09-Prototypes/north-star-v2/m/`, built from `/home/claude/north-star/work-full-m/`. Copy the source to `work-full-n/` and build to `north-star-v2/n/`. Load the `anthropic-skills:frontend-design` skill.

## Founder's words (round M review)
- "the nextdoor reviews section doesn't have enterprise trust vibe at all and doesn't have custom hustleXP icons to symbolize trust."
- "the header on the AI demo 'hustleXP  Example' looks gimmicky AI slop vibes, we need to seem like enterprise company."
- Accepted N2: service titles in Geist, tidy chips.
- Accepted N3: a second beat under the montage.

## 1. Custom HustleXP trust icons (new)
Design a small icon set drawn from the mark: the faceted bolt, its angles and its colors.
- **Grid and stroke:** 24px grid, 1.75px stroke.
- **Colors:** a two-tone finish with a lavender stroke and one faceted violet fill plane, using the mark tokens from round M.
- **Icons, at minimum:**
  - quote reviewed (a check inside a faceted shield or tag);
  - insured business (a shield with the bolt cut);
  - see the price first (a price tag with a facet);
  - local to the Eastside (a pin with a facet);
  - recommended by neighbors (two figures, or a house plus a speech facet).
- **Style:** they must read as one family next to the mark, crisp at 20, 24 and 32px. No emoji look, and none copied from icon libraries.
- **Delivery:** inline SVG symbols, plus a contact sheet at `work-full-n/icons-sheet.png`.
- **Where they go:** use them in the Nextdoor section. Do not add them to the locked trust section; I'll offer that to the founder as a suggestion.

## 2. Nextdoor section, made enterprise. Build two variants, A and B
Research how enterprise sites present proof: Stripe, Mercury, Ramp, Linear, Wise, Vercel (`05-References/landing/` has trust, truststrip and FAQ captures). Aim for verified facts, calm grids, icons, and testimonial cards with a clear source. No invented numbers, ratings or logos. The only true facts available are:
- "29 recommendations on Nextdoor";
- the three verbatim quotes, with the existing "…" cuts;
- the deck's promises: "See the price first", "Insured businesses", "Every quote reviewed".

Do not use "Pay after you approve" (retired), "verified" or any claim not in the deck. No Nextdoor logo or green.

- **Variant A, proof rail plus quote.** On the left, a rail of 3–4 proof facts, each led by a custom icon: "29 recommendations on Nextdoor" plus the deck promises. On the right, Julie's quote large, with Dennis below.
- **Variant B, testimonial cards.** A row of icon-led proof facts across the top, then 2–3 equal enterprise testimonial cards in the style of Linear or Vercel. Each card has a quote, a name and neighbourhood, a date, and a source line "Recommended on Nextdoor" with a small custom source icon.

Both variants use the dashboard texture system and Geist, and respect the "29" at 32px decision.

## 3. Hero demo card header. Build two variants, A and B
"HustleXP" plus the "Example" pill reads as AI slop. Mirror the real product's intake UI. Use:
- `05-References/product-states/ps-customer-intake-*`
- `ps-customer-intake-conversation-*`
- `/home/claude/north-star/research-l/dash/`

- **Variant A, product window chrome.** A 16px mark, then a real product title such as "New request", then a muted context line ("Gutter cleaning · Redmond"). Drop the pill.
- **Variant B, no header.** The card opens directly on the request row, with a slim status line ("Request · Draft") in product style.

In both variants the "Example" disclosure moves out of the card. Keep the existing caption under the card ("Businesses and prices are illustrative."). Nothing else in the hero changes.

## 4. N2: service titles and chips
- Service tile titles go from Manrope to Geist: 24px, and 30px on the lead tile, using the page's display tracking.
- "More services" becomes 8 equal chips; the 8th is "Describe your task" and links to /get-help.
- Keep every character whole: re-run the figure checker from 360 to 1440.

## 5. N3: a second beat under the montage
- **What:** a row of three wide stills under the montage video. No captions, and no visible pause button.
- **Where the stills come from:** extract them from the existing source clips as different moments and tighter crops, favouring hands and tools: rake close-up, pressure-wash detail, paint roller. Avoid repeating the montage's own opening frame.
- **Checks:** run the authenticity check (no logos or text). Apply the same warm grade, as webp.
- **Phone:** they become a 3-up row or a short horizontal scroller.
- **Later:** these get swapped for the founder's new clips when they arrive.

## 6. Preview toggles (P1)
Extend the preview-only switch:
- a global **Before / After** (Before shows round M exactly, at 0%);
- in After, a variant toggle for **Nextdoor A/B** and **Demo header A/B**.

Keep it in the nav row, dashed edge, hidden under `?poster`. URL params preselect it: `?nd=a|b&hdr=a|b&compare=before`. `build.py --no-compare` bakes in the default variants (A/A) and removes the switch.

## Check and deliver
- **Regression:** `regress.py compare m2 <index.html>` (After, default variants).
  - Allowed to differ: Nextdoor, the hero demo card header area, services, and the montage band.
  - Everything else must stay at 0%.
- **Before:** Before equals round M at 0%.
- **Hygiene:** every gate at 5 widths, for each variant combination: scanner, contrast, 44px, focus, reduced motion, overflow, collide, console, weight.
- **Captures:** `regress.py capture n`.
- **Side-by-sides** in `work-full-n/side/`: M | N-A | N-B for Nextdoor and for the demo header. Also M | N for services and the montage, and the icon sheet.
- **Report:** concise. Include your recommended variant for each, with reasons, and any new strings.

**Hard rules:** no git, no publishing, no spending. Write only in `work-full-n/`, `north-star-v2/n/`, `tools/baseline/n/` and the compare tool's output.
