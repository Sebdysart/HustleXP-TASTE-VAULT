---
tags: [hustlexp, design, tokens, motion]
---
# Motion  [decided 2026-11-20]

> **Landing and marketing pages: [[North Star Mode]] overrides this note where they conflict** (2026-11-24, after Sebastian rated the round 3 north star 4/10).

Motion explains what changed. It never decorates.

## Scale
| Token | Duration | Use |
|---|---|---|
| fast | 120ms | Press, hover colour, focus, checkbox, chip select |
| base | 200ms | Menus, popovers, toasts, a message appearing, a status pill changing |
| slow | 320ms | Sheets, drawers, step-to-step in intake, the request card filling in |

One easing for everything: `cubic-bezier(0.2, 0, 0, 1)`. No bounce or spring overshoot, nothing over 400ms except the two brand loops. Animate only `opacity` and `transform`. [updated 2026-11-24: the code has none of this yet. Home uses at least six easings and durations from 150 to 1200ms, and the FAQ animates `grid-template-rows`. Full list: [[Layout and Spacing]] → Code reconciliation]

The "two brand loops" are the Home night-sky loop and the loading/404 bolt turntable. Nothing else loops: not a photo rotation, not a typing demo, not a pulsing caret. [updated 2026-11-24: the vault named the loops in different places; now they are named here]

## Keep or add
- **Feedback:** press (colour plus a 1px scale-down), focus ring, chip select. Hover changes colour only. [updated 2026-11-24: "1px scale-down" means each edge moves in about 1px, so about `scale(0.99)` on a 200px button. The hero button uses `scale(0.97)`, which moves each edge about 4px]
- **State changes:** a chat message fades in and rises 4px; the progress panel ticks a step; a status pill cross-fades; a toast slides in. Skeletons (a static block or one slow shimmer) instead of spinners.
- **One hero moment per page at most:** /get-help, the request card filling in as the person types (driven by the real parser); Home, the night-sky loop; loading and 404, the bolt turntable. Videos are muted, inline, have a poster, pause offscreen and lazy load.
- **Route changes:** none, or a 120ms fade.

## Remove  [repo today]
| Name | Today |
|---|---|
| `drift-slow` / `drift-slower` | 28s / 40s ambient hero light [updated 2026-11-24: now only in `ui/aurora-background.tsx`, which nothing imports. Delete the keyframes] |
| `float-soft` | 7s float on the 3D characters [updated 2026-11-24: defined in `tailwind.config.ts`, used by nothing. Delete] |
| `kenburns` | 32s on hero photos [updated 2026-11-24: no longer used. Delete the keyframe] |
| Hero photo rotation | [updated 2026-11-24: new since the scan] A new photo every 8s with a 1.2s crossfade (`Hero.tsx:38-39`). Under reduced motion it still swaps photos, just without the fade. It's an ambient loop: one photo, or swap only on page load |
| `xp-pulse` | 2s pulsing dots [updated 2026-11-24: the keyframe is unused. The live pulses are Tailwind's `animate-pulse` (100 uses), including the caret in the Home intake demo] |
| `marquee` | 40s strips [updated 2026-11-24: defined, unused. Delete] |
| `border-beam`, border sweeps, `ShaderBackground` | Composer edge, Home [updated 2026-11-24: the shader runs behind How it works and the FAQ and has no reduced-motion check. As a page background it's Martin's call (DESIGN → Keep), but it has to stop under reduced motion] |
| Intake demo in How it works | [updated 2026-11-24: new since the scan] Retypes an example task in a loop (`HowItWorks.tsx:780`). Type once when it scrolls into view, then hold |
| Reveal-on-scroll on every section | `fade-up` 0.6s; keep at most one quiet reveal per page [updated 2026-11-24: Home no longer uses `fade-up`. The keyframe is still defined] |
| Lenis smooth scroll | Hijacks native scrolling [updated 2026-11-24: already removed from the code. Only the `package.json` dependency and a stale comment in `index.css:58` are left] |
| Flow step transition | 650ms `cubic-bezier(0.33,1,0.68,1)` becomes slow (320ms) [updated 2026-11-24: this is the home hero button (`.hx-hero-cta`, `index.css:10894-11012`): a 650ms fill, plus 800ms label and arrow moves on an overshoot curve, `cubic-bezier(0.34,1.56,0.64,1)`, which is a bounce. Replace it with a 120ms colour change to `#6D28D9`] |

Never on forms, quotes, payment, or the Ops and business work screens beyond feedback and state changes.

## Accessibility and performance
- `prefers-reduced-motion`: videos show their poster, fades become instant, nothing moves except focus.
- No layout shift from animation; 60fps on a mid-range phone; each video under about 1.5MB, webm plus mp4.

## Tools
The repo has `motion` (v13) in 6 files and 18 CSS keyframes. [updated 2026-11-24: now `motion` in 10 non-test files, 19 keyframes in `index.css` and 8 more in `tailwind.config.ts`] Keep `motion` for state changes and the request card; replace the rest with CSS transitions on this scale. No new animation libraries. For timing references, screen-record the reference apps first (what moves is filed in [[Landing References]] → Motion; those clips are frame captures, so measure real timing live); Higgsfield motion studies only as a fallback.

**Checks per pass:** list every animation in scope (kept, changed, removed), record a short capture of the hero moment, run a reduced-motion pass.

Related: [[Upgrade Plan]] · [[Taste Principles]]
