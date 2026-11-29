---
tags: [hustlexp, design, plan]
---
# HustleXP design upgrade: objective and plan (2026-11-20)

## Objective
Make every HustleXP page look as polished and trustworthy as Uber, DoorDash or Moov, while still being clearly HustleXP: dark, electric violet, the crystal bolt. No AI-template tells and no claims we can't back up. The business reason is the real bottleneck: people who start a request but don't finish intake. Intake completion is the number to watch.

## How we work
The planning session writes prompts, reviews each fresh session's output, and keeps the vault, `DESIGN.md` and the skill stack healthy. Fresh sessions do the building. Prompts so far: `claude/asset-round-4-prompt.md` (assets), `claude/upgrade-pass-1-brief.md` (slop removal, Home + /get-help + signed-in background), `claude/kit-lab-1-moov-prompt.md` and `claude/kit-lab-1-prompt.md` (component kit, paused).

**Reordered 2026-11-20 (Sebastian):** remove the AI slop first. Kit Lab 1 combined cloning with tailoring and critique in one session, and the output wasn't what we wanted. Slop removal is subtractive and checkable (scanner score, like-for-like screenshots), and `DESIGN.md` already specifies each replacement, so it doesn't need the kit. The kit resumes after the removal passes, as clone-only sessions.

**Page backgrounds (2026-11-20):** Martin's call. This replaces the earlier "stay dark and flat" decision; pass 1's background changes are not to be used. See [[DESIGN]] → Keep.

**Handed to Martin (2026-11-20, Sebastian):** Martin now leads the UI work. His starting point is the AI-slop scan of `dev` (`claude/ai-slop-scan-2026-11-20.md`, also `docs/design/` on the design branch; summary in [[avoid-ai-design]]). Pass 1 is on `feat/upgrade-pass-1-20261120` for him to take or cherry-pick, minus its background changes; the pass 2 brief (`claude/upgrade-pass-2-brief.md`) is his to use or not.

## Done means
- All 66 pages have a before/after pair, and the after holds up next to the reference board.
- The AI-design checker finds zero high-severity issues site-wide and far fewer medium ones.
- WCAG AA contrast on real screenshots; one type scale; one spacing scale; one motion scale; a small shared component set used everywhere.
- No behaviour changes: same routes, flows and analytics events; tests passing.
- Intake completion measured before and after.

## Plan
| # | Stage | Who | Gate |
|---|---|---|---|
| 0 | Foundation: vault, `DESIGN.md` v3, before set (66 pages), asset prompt, screenshot harness (`tools/shots/` on the design branch) | Done | — |
| 1 | Assets round 4: A–D done and reviewed ([[Approved Assets]]); F objects and the two H loops downloaded, not yet reviewed; logo-patch fixes still open | Sebastian picks | Kept set approved |
| 2 | **Pass 1, slop removal on Home + /get-help** (`claude/upgrade-pass-1-brief.md`, branch `feat/upgrade-pass-1-20261120`): remove the tells with DESIGN.md's replacements, fix the mobile gap and send button. Its background changes are dropped (Martin's call). No new components, layouts or imagery | Built; Martin takes or cherry-picks | Before/after approved (Home, /get-help) |
| 3 | Pass 2, slop removal in shared chrome + global CSS: header, footer, all-caps labels, ambient animation, smooth scroll, dead CSS | Session | Before/after on all 66 pages |
| 4 | Pass 3, slop removal in intake after submit: chat, progress panel, address step; the "65 inch" bug | Session + Martin | Before/after; intake works end to end on dev |
| 5 | Pass 4, slop removal on product pages: customer → business → Provider OS → Ops | One session per area | Before/after per area |
| 6 | **Component kit from references, clone-only** (see below), then a separate step to tailor and adopt it page by page | Session; Sebastian picks; Martin reviews | A kit page showing every component, next to its reference |
| 7 | Final check: full after set, checker, contrast, side-by-side with the reference board, intake completion compared | Session + Sebastian | Sign-off; Martin merges dev → main |
| 8 | Later: real photos of pilot jobs (with permission) replace generated ones | Sebastian | — |

## Stage 6: component kit from references (paused until the removal passes are done)
Kit Lab 1 (`claude/kit-lab-1.md`) is kept as study material only; its scale measurements may be reused.

When it resumes, split it so each session does one thing:
1. **Collect product references.** Product screens, not marketing: order/job tracking, price breakdown and receipt, offer/quote card, list rows and tables, page headers, empty states, bottom sheet, toast, settings forms. Target 15–20 screens in `05-References/external/`.
2. **Clone only (one session).** Rebuild each component 1:1 in HTML/CSS with the reference's own content; overlay and difference-check until it matches; record the measurements. No translation, no critique rounds, no HustleXP styling.
3. **Tailor (a later, separate session, only after Sebastian reviews the clones).** Re-skin the approved clones to HustleXP tokens and content.
4. **Promote** the winners into a kit page that renders every component and state.

Replicas are study material and stay in the vault. They never ship, and no reference brand's logo, imagery or copy goes into the product.

## Fallback if it still looks generic
- **Motion:** first collect screen recordings of the reference apps (Uber, DoorDash, Moov) and copy timing and choreography from them. If a brand moment still feels generic, generate short Higgsfield motion studies of that moment (request card filling, bolt reveal) as direction only.
- **UI:** generated UI video is a last resort. Video models garble text and invent states, so it is mood reference at most, never a spec.
- **Static UI:** more reference clones beat more generated mockups.

## Rules for every stage
- One design skill per piece of work (avoid-ai-design for removal passes). See [[Design Skills]].
- Code follows the approved assets. Mockups are direction only: never shipped as images; real states stay in code.
- Trust: never present a generated person as a real provider or customer; "HustleXP platform fee", never "payout"; no ratings or guarantees we don't have.
- Branch off `design/contract-20261119` → dev for Martin's review → main. A session never pushes to main or dev.
- Verify with the screenshot harness in `tools/shots/` (README there): it renders every page, signed-in ones included, locally with sample data, so before/after compare like for like.

## Motion
Motion explains what changed. It never decorates.

**Scale (set in the removal passes)**
| Token | Duration | Use |
|---|---|---|
| fast | 120ms | Press, hover colour, focus, checkbox, chip select |
| base | 200ms | Menus, popovers, toasts, a message appearing, a status pill changing |
| slow | 320ms | Sheets, drawers, step-to-step in intake, the request card filling in |

One easing for everything: `cubic-bezier(0.2, 0, 0, 1)` (fast out, gentle stop). No bounce, no spring overshoot, no motion over 400ms except the two brand loops. Animate only opacity and transform.

**Keep / add**
- **Feedback:** button press (colour plus 1px scale-down), focus ring, chip select. Hover changes colour only, no lift.
- **State changes:** a chat message fades in and rises 4px; the progress panel ticks a step; a status pill cross-fades; a toast slides in. Skeleton loaders (a static block or one slow shimmer) instead of spinners.
- **The hero moment (one per page at most, after the removal passes):**
  - /get-help: the live request card fills in as the person types, driven by the real parser.
  - Home: the night-sky loop video behind the hero.
  - Loading and 404: the bolt turntable video.
  - Videos are muted, play inline, have a poster image, pause offscreen, and are lazy loaded.
- **Route changes:** none, or a 120ms fade.

**Remove** (pass 1 on Home and /get-help, pass 2 everywhere else)
- ShaderBackground, `border-beam` and border sweeps
- `drift-*`, `kenburns`, `float-soft` on characters, `xp-pulse`, `marquee`
- reveal-on-scroll on every section (keep at most one quiet reveal per page)
- Lenis smooth scroll (it hijacks native scrolling)
- the 650ms step transition (becomes 320ms)

**Never** on forms, quotes, payment, or the Ops / business work screens beyond feedback and state changes.

**Accessibility and performance**
- `prefers-reduced-motion`: videos show their poster; fades become instant; nothing moves except focus.
- No layout shift from animation.
- 60fps on a mid-range phone.
- Video under ~1.5MB, with a webm and an mp4.

**Tools:** the repo already has `motion` (v13) in 6 files and 18 CSS keyframes. Keep `motion` for state changes and the request card; replace the rest with CSS transitions using the tokens. No new animation libraries.

**References for motion:** screen recordings of the reference apps first; Higgsfield motion studies only as the fallback above.

**Checks per pass:** list every animation in scope (kept / changed / removed), record a short screen capture of the hero moment, and run a reduced-motion pass.
