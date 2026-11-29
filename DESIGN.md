---
version: alpha
name: HustleXP
description: Local help on Washington's Eastside, booked through vetted local businesses. Keep the current site's identity (dark, electric violet, the crystal bolt) and remove everything that makes it look generated.
mode: upgrade   # this contract upgrades the existing site; it is not a redesign
tokens: tailwind.config.ts and src/index.css :root   # the current repo tokens are the system; do not add a parallel token set
colors:
  canvas: "#07060B"        # --hx-surface-canvas, the site background (keep)
  night: "#29272E"         # night surfaces (keep)
  night-ink: "#F5F4F2"     # text on dark (keep)
  night-ink-muted: "#D1CCD5"
  night-ink-dim: "#B5AFBD"
  signal: "#7C3AED"        # xp.dark: the ONE primary action, flat fill; white text 5.7:1 (measured in pass 1), hover #6D28D9 7.1:1
  signal-hover: "#6D28D9"
  link: "#B69CFF"          # violet links and the focus ring on dark; 8.8:1 on canvas [updated 2026-11-24: recomputed; 8.6 is on #0B0A14]
  brand: "#A855F7"         # xp: the logo family; for the mark and tier Pro only, never body text on light
---

# HustleXP design contract v3: upgrade the current site (2026-11-19)

**This replaces the v1/v2 redesign contracts.** Sebastian's call after three redesign explorations (light Uber-style, dark v2, logo-pushed v4): the current site already matches the logo, so we **upgrade it in place**. Its layout, dark look, photography, 3D trade characters and the composer centrepiece stay. What goes is every pattern that makes it read as AI-generated. Reasoning and history: HustleXP Taste Vault, https://claude.ai/artifact/LGLutoFLphg7mAkReeAAZs (Taste Principles → Rejected directions).

**Landing and marketing pages run in north-star mode (2026-11-24):** see the vault's North Star Mode note. Violet fields, floating product cards with elevation, one scripted AI-intake demo, display type and people at scale are allowed there; the genuine tells in Remove stay banned.

**One-line test:** after a pass, the page should look like the same HustleXP, designed by a careful person. If a change makes it look like a different brand, undo it.

## Keep (the identity)
- Dark canvas `#07060B` and the existing night surfaces; Manrope 800 headlines; the crystal bolt logo (`public/hustlexp-mark.png`) and wordmark.
- Electric violet as the brand colour, taken from the logo.
- The home hero's real-work photography and layout; the 3D trade characters; the /get-help composer as the page's centrepiece; the V4 intake.
- Existing tokens in `tailwind.config.ts` / `src/index.css`. Reuse them; do not introduce a new token file.
- **Page backgrounds are Martin's call (Sebastian, 2026-11-20, supersedes the flat rule below).** The scan and the removal passes leave the page backgrounds (`.continuity`, `.hx-dark-product-page`, `.hx-customer-task-page`, sign-in atmosphere, `ShaderBackground`) as Martin sets them. Everything else in Remove still applies.
- *Earlier proposal, not in force:* **Signed-in background (2026-11-20):** every signed-in page sits on flat `#07060B` with nothing behind the content. The work area may sit one flat step lighter (`#0B0A14`, the existing `--hx-cinematic-canvas`). Cards `#15121B`, raised surfaces `#29272E` (`night`), 1px `rgba(255,255,255,0.08)` border; no gradient fills, glows, beams or texture. The active nav link is a solid 2px `#B69CFF` underline; navbar and footer edges are 1px hairlines in the same border colour. Sign-in uses solid inputs on the flat canvas. Imagery only when it is real content (the job's own photos). No brand band for now: look at the flat version first.

## Remove (the tells, from the avoid-ai-design scan of Home + /get-help, 2026-11-19: 41 findings, P0 4 · P1 24 · P2 13)
| Tell | Where today | Replace with |
|---|---|---|
| Purple/indigo gradients on buttons, backgrounds, text (C1, C6) | `index.css` (`--hx-primary-gradient`, `grad-hero`, gradient headline text), `HowItWorks`, `ConversationChecklist` | Flat `signal` fill for the primary button; flat dark surfaces; headline text one solid colour |
| Animated glowing composer border, glow shadows, orbs/blobs (C5, C11, `border-beam`) | `index.css` (`hx-landing-composer`), `/get-help` | Static 1px border; on focus a solid 2px `link` ring. No glow |
| Ambient motion: drift, kenburns, shimmer outside loading, bounce easing (M4) | `index.css` keyframes, hero | Static. Motion only on interaction or state change: 120ms (press, focus), 200ms (menus, toasts), 320ms (sheets, intake steps), one easing `cubic-bezier(0.2,0,0,1)`, opacity and transform only (vault → Motion) |
| Shader / aurora / grain / faint grid backgrounds (L10) | `ShaderBackground` on Home, `bg-grid-faint`, `radial-xp` | Remove. Plain canvas or the photo |
| Glassmorphism (K3) | `index.css`, `MobileCTABar`, `ConversationChecklist` | Solid `night` surface with a 1px border |
| Tracked uppercase eyebrows/labels (SD4) | `Hero` ("LOCAL HELP, STRUCTURED."), `HowItWorks` (6+), conversation and task-builder labels | Sentence-case labels in the body face, a step smaller, untracked; drop eyebrows above headlines |
| One accented headline word (SD5) | `Hero` ("list, **handled.**") | Whole headline one colour |
| Middle-dot meta strings, "WORD — fragment" labels (SD4d, SD4w) | `HowItWorks`, `ConversationIntake`, `engine.ts`, `Navbar` | Separate elements, or a comma |
| Arrow glued to CTA text, Sparkles/Zap/ArrowRight decoration (CP3, I3) | `Hero`, `HowItWorks`, task-builder, V4 intake | Plain labels; keep Lucide only for functional icons (close, back, check, upload) |
| Coloured side-stripes on cards (K4), one radius + soft shadow everywhere (K2), every card lifts on hover (M8) | `index.css` | Border only; hover state only on clickable things, and it changes colour, not position |
| Emerald as a stand-in accent (SD8) | `HowItWorks` | Status colours only for status |
| Violet glow and diagonal beams behind every signed-in page and /get-help; corner glows on product shells; gradient panel fills; gradient nav and footer lines; unread-row gradient; auth vignette, facet strip and glass | `.continuity` `::before`/`::after` in `src/components/ProductSurfaces.module.css` (applied to `<main>` in `App.tsx` on every non-Home route), `.hx-dark-product-page`, `.hx-customer-task-page`, `--hx-panel-*`, `.hx-app-nav-link*`, `.hx-app-navbar::after`, `.hx-product-footer::before/::after`, `.hx-app-notification-row-unread`, `.hx-auth-*` | Flat canvas per Keep → Signed-in background; flat surfaces with 1px borders; solid 2px `#B69CFF` active underline; 1px hairlines |
| A second violet button in the header ("Post a task") on pages whose hero has the primary action | `Navbar` / `LandingNavbar` | Outline/secondary style there |

## Fix (UX and trust)
- `/get-help` mobile: remove the large empty gap under the composer so services start on the first screen.
- Composer placeholder: one concrete example; the send button is muted until there is text, then `signal`.
- Never invent numbers, ratings, reviews, guarantees or "X pros nearby". Fee wording to customers matches checkout ("HustleXP platform fee"); never "payout".
- AI-generated people are allowed for brand imagery: never named, quoted, rated or presented as real providers or customers; no text or logos on their clothing.
- Accessibility: WCAG AA on real pixels (including text over photos), visible 2px focus ring, 44px touch targets, `prefers-reduced-motion` respected everywhere.

## Pass plan (one PR per pass, smallest blast radius first)
1. **Home + /get-help entry, plus the signed-in background**: `Home.tsx`, `Hero.tsx`, `HowItWorks.tsx`, `FAQ.tsx`, `ShaderBackground` usage, the /get-help landing composer and service browser, plus only the `index.css` rules those use; and the signed-in background layer and global rules in Remove (`.continuity` and the selectors listed with it), which affects every signed-in page.
2. **Shared chrome**: `Navbar`, `LandingNavbar`, `Footer`, `MobileCTABar`, global `index.css` tokens/keyframes (remove dead ones: `grain`, `aurora-background`, `shiny-button` are unused).
3. **Intake flow after submit**: conversation and task-builder screens (labels, checklist glass, icons).
4. **Product pages**: task detail, quotes, payment, business and Provider OS screens, surgical only.

## Checks before any pass ships
1. `node <avoid-ai-design>/scripts/detect.mjs <changed files>`: P0 = 0 and P1 lower than before on every changed file; no new tell anywhere.
2. Before/after screenshots at 390×844, 768×1024 and 1440×900 for every changed page, side by side.
3. Behaviour parity: same routes, submit flow, analytics events and tests (update copy assertions deliberately, never delete tests).
4. Build, typecheck, lint, tests compared with the base branch.
