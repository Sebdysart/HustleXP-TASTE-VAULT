---
tags: [hustlexp, design, principles]
---
# Taste Principles

> **Landing and marketing pages: [[North Star Mode]] overrides this note where they conflict** (2026-11-24, after Sebastian rated the round 3 north star 4/10).

**Bar:** as polished and trustworthy as Uber, DoorDash and Moov. **One-line test (from [[DESIGN]]):** after a change, the page should look like the same HustleXP, designed by a careful person. If it looks like a different brand, undo it. If it looks like a template an AI would make, redo it.

[[DESIGN]] is the contract. This note explains the taste behind it. Where they disagree, DESIGN wins.

## 1. Upgrade in place  [decided 2026-11-19]
Keep the identity: the dark canvas `#07060B`, electric violet taken from the logo, the crystal bolt, Manrope 800 headlines, the home hero's photography, the 3D trade characters and the /get-help composer. The work is removing the tells, not a redesign.

## 2. Violet has one job  [decided]
- The one primary action per view is a flat `#7C3AED` fill with white text (5.7:1), hover `#6D28D9`. Links and the focus ring are `#B69CFF`. `#A855F7` is for the mark and the Pro tier only.
- No gradients on buttons, cards, panels or text. A second violet button on the same screen becomes secondary; the header's "Post a task" is secondary when the hero already has the primary.
- Mark real primaries `avoid-ai-design-ignore: C2` so the scanner stops flagging the brand colour.

## 3. Flat surfaces, hairline borders  [decided]
- Cards `#15121B`, raised surfaces `#29272E`, 1px `rgba(255,255,255,0.08)` borders. Depth comes from one surface step plus a border, not shadows.
- No glass, glow, orbs, beams, aurora, grain or faint grids. No coloured side-stripes on cards.
- Page backgrounds are Martin's call (2026-11-20). Everything else here still applies.

## 4. Loud headline, quiet everything else  [decided]
- Headlines: Manrope 800, short (3–7 words), sentence case, one colour. No accented word, no gradient text.
- Labels: sentence case, one step smaller, untracked, muted colour. No eyebrows above headlines, no tracked all-caps.
- Meta: separate elements or commas, not "A · B · C".

## 5. Real-looking people, real work  [decided 2026-11-19]
- AI-generated people and scenes are allowed for brand imagery. Never name, quote or rate them, and never present them as real providers, customers or staff. Never pair one with a claim.
- Quality bar: check hands, faces, tools, and any text or logo at full size. Workwear brand patches count as logos. Any visible artifact is a reject.
- Eastside settings, PNW light, real work being done. Real pilot-job photos replace generated ones as they come in.
- The 3D trade characters stay as one system: same lighting, mostly neutral, one violet accent, one per card.

## 6. The product is the illustration  [from references]
- Show real product states in code ("Quote ready", "Scheduled", "Proof uploaded"), never as images. Only states that exist in the product.
- Never show a rating, review count, earnings figure or "pros nearby" count we can't back.

## 7. Say it plainly, fine print right there
- A promise with its condition under it: "Review a local business's quote before choosing and paying."
- Customer copy says "HustleXP platform fee", never "payout". See [[Voice in UI]].

## 8. Organized, not decorated
- Menus and lists: icon + title + one line, aligned (the Moov menu). Whitespace does the work.
- Icons only when they do something (close, back, check, upload). No Sparkles, Zap or decorative arrows.

## 9. Motion explains a change  [decided 2026-11-20]
Feedback and state changes only; one scale and one easing. At most one hero moment per page. See [[Motion]].

## 10. Accessible on real pixels
WCAG AA measured on screenshots (text over photos included), a visible 2px focus ring, 44px touch targets, `prefers-reduced-motion` respected everywhere. Mobile first at 390px.

## Do and don't
| Do | Don't |
|---|---|
| Flat `#7C3AED` for the one primary action | Violet gradients, glows, sheen, a second violet button |
| Flat cards with a 1px border | Glass, glow shadows, side-stripes, every card lifting on hover |
| One-colour Manrope 800 headline | A violet word, gradient text, an eyebrow above it |
| Sentence-case labels | Tracked all-caps labels |
| "Sat, 9am" or two separate elements | "Sat · 9am" middle-dot strings |
| Plain button labels | "Review quotes →" arrows welded to labels |
| Static surfaces; motion on state change | Drift, kenburns, pulsing dots, border sweeps, smooth-scroll hijack |
| Generated people, unnamed and unquoted | A generated person presented as a real provider or customer |
| Real product states in code | Fake ratings, review counts, "thousands of jobs" |
| Tier colours on provider identity and progress | Gamification near money, refunds or disputes |

## Rejected directions (don't repeat)
- **Light, Uber-style redesign** (get-help v2 run 1, 2026-11-19): read as an Uber clone.
- **Dark redesigns v2–v4** (2026-11-19): didn't match the logo; v4 "nah its bad". The current site already matches the logo, hence upgrade in place.
- **A condensed display face** (Archivo, Barlow Condensed): dropped with v3; Manrope 800 stays.
- **A white pill composer on a flat violet field (DoorDash) or Uber's stacked What/Where form on /get-help:** superseded by v3; the composer stays, minus its glow.
- **Flat-everywhere signed-in background** (pass 1): superseded; backgrounds are Martin's call.
- **A footer of an empty street:** rejected. The footer scene shows happy customers and providers together.
- **Footer v1, one staged golden-hour street tableau** (2026-11-22): "looks super AI". The same goes for montage shots of two people interacting on cue (a door held open, a goodbye wave). Use a montage of single people doing ordinary tasks, with one shared look.
- **Cloning, tailoring and critique in one session** (Kit Lab 1): drifted. Clone-only sessions first, tailoring later.
- **"The left 40% is near-black" in image prompts:** produced hard black panels. Ask for a natural dark foreground instead.

Related: [[AI Slop Tells]] · [[Reference Board]]
