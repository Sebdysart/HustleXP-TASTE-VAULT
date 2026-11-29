# Dashboard textures (not colors): business dashboard and Provider OS

Source: `/home/claude/hustlexpsitefinal`, read-only at `origin/main` @ `fbd4435` (2026-11-24 21:43), using `git show` and `git grep` only. No worktree, branch or commit was made. The live business demo (https://www.hustlexp.app/demo/business, real product pages on a fake backend) was walked with Playwright to confirm which rule wins in the cascade. `index.css` has the same selector defined up to five times across `@layer components` blocks and unlayered overrides, so every value below is the **computed** winner, with the source line it comes from.

Evidence in `dash/`: `dashboard-1440.png`, `dashboard-active-1440.png`, `proposals-1440.png`, `proposal-1440.png`, `proposal-filled-1440.png`, `task-1440.png`, crops `crop-dash-tile.png`, `crop-dash-taskrow.png`, `crop-dash-pipeline.png`, `crop-dash-readiness.png`, `crop-dossier.png`, `crop-instrument*.png`, `crop-task-exec*.png`, `crop-task-controls.png`, plus `computed-*.json`. The older captures `05-References/product-states/ps-business-*` show the same surfaces. Scripts: `scripts/demo_walk*.py`.

**What the founder is seeing.** The dashboard reads as "textured" without any noise, grain or pattern. Four moves do it:
1. Every panel is a **tonal diagonal surface**: the same dark hue, a touch lighter and more violet at the top-left, falling to near-black at the bottom-right.
2. **Hairlines everywhere at 5–9% white** (or 13–14% violet): panel edges, row dividers, well edges.
3. **Nesting**: panel → inset well → row. Each layer is darker and has its own 1px edge.
4. **Tight under-shadows** that only show below the bottom edge, so panels sit on the canvas without a halo.

A few small violet marks sit on top: a 2px stage bar, a 1px context rule and a clipped corner facet.

Legend: ⚠ conflicts with `rules-ns.md` (no gradients, glows or glass; no caps eyebrows). These are listed, not dropped, since the founder may unlock them.

---

## A. Card chrome

### A1. Tonal diagonal panel surfaces ⚠ gradient
The product's three panel tokens. Every business card uses one of them, or an inline copy of one.
```css
/* src/components/ProductSurfaces.module.css:2-6 */
.workspace {
  --hx-panel-feature: linear-gradient(145deg, rgba(38, 24, 58, 0.82) 0%, #12101a 46%, #0c0b11 100%);
  --hx-panel-standard: linear-gradient(155deg, #17121f 0%, #100e18 48%, #0d0c12 100%);
  --hx-panel-utility: linear-gradient(155deg, #121019 0%, #0e0d14 55%, #0b0b10 100%);
}
/* :33-39 */
.workspace.task :global(.hx-task-execution-panel) { background-image: var(--hx-panel-feature); }
.workspace.task :global(.hx-task-controls-panel) { background-image: var(--hx-panel-utility); }
```
The same idea, inline in the dashboard:
```
BusinessDashboard.tsx:771   Work pipeline panel   bg-[linear-gradient(155deg,rgba(34,23,52,0.94)_0%,rgba(18,15,27,0.985)_42%,rgba(13,12,18,1)_100%)]
BusinessDashboard.tsx:1041  Overview metric tile  bg-[linear-gradient(145deg,rgba(38,24,58,0.82)_0%,rgba(18,16,26,0.98)_46%,rgba(12,11,17,0.99)_100%)]
BusinessDashboard.tsx:1467  Readiness panel       bg-[linear-gradient(155deg,rgba(35,23,54,0.9)_0%,rgba(17,15,25,0.98)_48%,rgba(12,11,17,1)_100%)]
BusinessDashboard.tsx:1610  Active task row       bg-[linear-gradient(155deg,rgba(21,16,32,0.9)_0%,rgba(10,9,14,0.985)_52%,rgba(8,8,12,1)_100%)]
BusinessProposals.tsx:143   Request card          bg-[linear-gradient(180deg,rgba(16,14,24,0.92),rgba(11,10,18,0.92))]
```
Used on: the dashboard metric tiles, pipeline, readiness, task rows, task workflow panel and controls rail. It's the single biggest contributor to the "polish". On our colors it would be the K.1 fill at the top-left, falling about 30% darker by the bottom-right, the same hue. The lift is about 3–5 L* units, so it reads as light on a surface, not as a decorative gradient.

### A2. Hairline edges: neutral or violet-tinted
```
BusinessDashboard.tsx:771,1041   border border-violet-400/[0.14]          → rgba(167,139,250,0.14)
BusinessDashboard.tsx:1467       border-[rgba(167,139,250,0.13)]
index.css:4413-4427              .hx-task-execution-panel, .hx-task-controls-panel { border: 1px solid rgba(255,255,255,0.09); border-radius: 11px; }
index.css:3841-3845              .hx-proposal-instrument { … border-color: rgba(255,255,255,0.095); }
index.css:2409-2415              .hx-job-dossier { border: 1px solid rgba(255,255,255,0.075); border-radius: 11px; … }
BusinessProposals.tsx:142        border border-white/[0.07]                (request card)
```
The dashboard overview uses violet hairlines (13–14% `#a78bfa`). The task and proposal workspaces use neutral ones (7.5–9.5% white). K.1 uses 14% white (`--line-strong`) on `.surface`, which reads brighter and greyer. **On hover**, cards raise the edge, not the fill: `hover:border-violet-300/30` (`:1041`), `hover:border-violet-300/[0.34]` (`:1615`).

### A3. Tight under-shadow
```
BusinessDashboard.tsx:771    shadow-[0_24px_60px_-44px_rgba(0,0,0,0.95)]
BusinessDashboard.tsx:1041   shadow-[0_20px_48px_-38px_rgba(0,0,0,0.95)]
BusinessDashboard.tsx:1611   shadow-[0_20px_42px_-34px_rgba(0,0,0,0.95)]    hover: 0_24px_50px_-34px_rgba(0,0,0,0.98)
index.css:4430-4453          .hx-task-execution-panel { … box-shadow: 0 22px 60px -44px rgba(0,0,0,1); }
index.css:4488-4503          .hx-task-controls-panel { … box-shadow: 0 18px 50px -40px rgba(0,0,0,0.98); }
index.css:2651-2655          .hx-job-dossier { … box-shadow: 0 18px 46px -38px rgba(0,0,0,0.95); }
```
The spread is negative and nearly equal to the blur (−38 to −44px against 48–60px), so the shadow only shows as a dark pool under the bottom edge, with no grey halo on the sides. Compare K.1 `--lift: 0 24px 48px -12px rgba(0,0,0,.55), 0 2px 6px rgba(0,0,0,.35)`, which haloes all four sides.

### A4. Radius ladder (shape, listed for completeness)
Panels 11–12px (`rounded-[12px]`, `border-radius: 11px`); wells 8–10px (`rounded-[9px]`, `.hx-panel-shape` = `--hx-radius-panel: 10px`, `index.css:34,578`); icon wells and buttons 7–8px (`--hx-radius-button: 7px`); pills 999px. Older list surfaces: request card 22px, list panel 28px (`BusinessProposals.tsx:113,141`). K.1 uses 20/28/10. The texture board keeps K.1's radii so only texture changes.

### A5. Top-edge inner highlight (on buttons, not cards)
```
index.css:2835-2847   .hx-proposal-submit { … border: 1px solid rgba(192,124,255,0.18); background: #6922cf;
                        box-shadow: inset 0 1px rgba(255,255,255,0.08), 0 14px 30px -24px rgba(111,34,209,0.95); }
Navbar.tsx:2187       shadow-[inset_0_1px_0_rgba(255,255,255,0.12)]          (nav "Post a task")
index.css:3631-3648   .hx-app-post-task { … box-shadow: inset 0 1px rgba(255,255,255,0.075); }
```
In the dashboard, 1px top highlights live on violet buttons. Cards don't use them, because the tonal surface (A1) does that job. K.1's service tiles already use `inset 0 1px 0 rgba(255,255,255,.09)`.

## B. Layered surfaces and wells

### B1. Cap + body (the "Job dossier") ⚠ gradient on the cap
```css
/* index.css:2409-2421 (dark layer, wins) */
.hx-job-dossier { overflow: hidden; border: 1px solid rgba(255,255,255,0.075); border-radius: 11px; background: #0d0c12; box-shadow: 0 18px 48px -34px rgba(0,0,0,0.95); }
.hx-job-dossier-cap { padding: 1.35rem 1.45rem; border-bottom: 1px solid rgba(255,255,255,0.065); background: linear-gradient(125deg, #111016, #15111c); }
/* index.css:1916-1926: an angled light sheet across the cap's right side */
.hx-job-dossier-cap::after { content: ''; position: absolute; right: -18%; top: -65%; width: 56%; height: 220%; transform: rotate(8deg);
  background: linear-gradient(130deg, transparent, rgba(129,43,227,0.12), rgba(221,179,255,0.06), transparent); pointer-events: none; }
/* index.css:1937-1944 + 2425-2428: a 2px violet facet on the cap's bottom edge, right-aligned */
.hx-dossier-facet { position: absolute; right: 1.3rem; bottom: 0; width: 4rem; height: 2px; background: linear-gradient(90deg, transparent, #7626dc, #b76dff); }
```
Used on: the business proposal page, left column "What you're quoting" (`BusinessProposalDetail.tsx`, `BusinessOpportunityWorkspace.tsx`). Two tones in one card, split by a 6.5%-white hairline: the head is a slightly lighter strip and the body is the base. This is the clearest **layered surface** in the product. A flat version keeps the two flat tones plus the hairline.

### B2. Inset wells (darker box, own hairline)
```
BusinessTaskDetail.tsx:713    tracker well     mt-6 rounded-[9px] border border-white/[0.055] bg-black/10 px-4 py-3.5 sm:px-5
ServiceAddress.tsx:29         address well     hx-panel-shape … border border-border bg-white p-5
  + index.css:5718-5729        .hx-task-control-slot .bg-white { background: #111017 !important; … }   → computed border rgba(255,255,255,0.086), radius 10px
index.css:4997-5050           proof drop       .hx-task-proof-drop { … border: 1px solid rgba(255,255,255,0.105); border-radius: 8px;
                                                 background: radial-gradient(340px 180px at 100% 0%, rgba(107,33,190,0.07), transparent 68%), #100f15; }   ⚠ radial wash
EmailOnlyUpdatesNotice.tsx:38 notice           border-violet-400/20 bg-violet-500/[0.04]   (rounded-[10px] border p-3)
```
A well is **darker than its panel** (`bg-black/10` over the panel, or a fixed `#100f15`/`#111017`) with its own 5.5–10.5% hairline. K.1 has one well (`.said`, `--inset #0d0b14`, no edge). The dashboard always gives wells an edge.

### B3. Icon well
```
BusinessDashboard.tsx:1053   h-9 w-9 items-center justify-center rounded-[8px] border border-violet-300/[0.12] bg-violet-400/[0.055] text-violet-200/60
                             group-hover:border-violet-300/25 group-hover:bg-violet-400/[0.09] group-hover:text-violet-200
index.css:5111               .hx-task-proof-drop-icon { width: 2.4rem; height: 2.4rem; border: 1px solid rgba(255,255,255,0.09); border-radius: 7px; background: rgba(255,255,255,0.035); color: #8b42d9 }
```
Used on: the four overview metric tiles (top-right corner) and the proof upload. A 36px square, 8px radius, with a 12% violet edge on a 5.5% violet fill and the icon at 60% violet-white. It works as a "socket" that makes a tile look instrumented.

### B4. One frame with internal columns (Provider OS) ⚠ faint gradients
```css
/* ProviderOsDashboard.tsx:322 */  hx-provider-os-workspace mt-8 overflow-hidden rounded-[14px] border border-white/[0.09] lg:grid lg:grid-cols-[minmax(240px,280px)_minmax(0,1fr)]
/* :624 */  border-b border-white/[0.09] lg:border-b-0 lg:border-r          (column split)
/* :802-815: client rows */
'relative flex w-full items-center justify-between gap-3 border-b border-white/[0.05] px-5 py-3 text-left transition-colors',
selected ? 'bg-[#7c3aed]/[0.14] text-white' : 'text-white/[0.78] hover:bg-white/[0.03] hover:text-white'
<span aria-hidden="true" className="absolute inset-y-0 left-0 w-[2px] bg-[#8b5cf6]" />          (selected bar, flat)
/* index.css:10303-10327 */
.hx-provider-os-workspace { position: relative; background: linear-gradient(105deg, rgba(255,255,255,0.018), rgba(255,255,255,0.006) 48%, rgba(124,58,237,0.018)); }
.hx-provider-os-workspace::before { content: ''; position: absolute; inset: 0; pointer-events: none;
  background: linear-gradient(130deg, transparent 0%, transparent 73%, rgba(139,92,246,0.025) 73.1%, transparent 91%); }
```
The source comment says it all: "Quiet branded depth — no glassy card language … One coherent operating surface. Slightly lifted from the canvas without becoming a card." The structure: one 14px frame, columns split by 9% hairlines, rows by 5% hairlines, and the selected row marked with a flat 2px violet bar and a 14% violet fill. It's the most enterprise-looking pattern in the repo, and except for the two near-invisible gradients it is rule-clean.

## C. Dividers

### C1. Row hairlines
```
BusinessDashboard.tsx:1476   mt-5 divide-y divide-white/[0.07]                 (readiness rows; row = py-3 first:pt-0 last:pb-0, :1521)
index.css:5551-5566          .hx-task-control-slot { padding-block: 1.3rem; border-top: 1px solid rgba(255,255,255,0.07); }   (task controls rail)
BusinessDashboard.tsx:1667   mt-5 border-t border-violet-400/[0.08] pt-4      (footer strip inside each task card)
BusinessTaskDetail.tsx:1089  mt-8 border-t border-white/[0.075] pt-5          ("What happens next" strip)
index.css:2674-2687          .hx-schedule-row { … padding: 1rem 0.9rem; border-bottom: 1px solid rgba(255,255,255,0.07); }
ProviderOsDashboard.tsx:987  … border-b border-white/[0.05] px-5 py-4 hover:bg-white/[0.025]
```
These rules always run edge-to-edge inside the card's padding, at 5–8% white. A card is a stack of strips, not one box of text. The task card footer (`:1667`) uses a violet-tinted 8% rule to set off its status-and-money line.

### C2. Dashed empty state
```
BusinessDashboard.tsx:1549   rounded-[8px] border border-dashed border-white/[0.09] bg-white/[0.02] px-5 py-8
```

## D. Light and facets

### D1. Clipped corner facet ⚠ gradient in source; a flat version is possible
```css
/* index.css:3848-3864 (the proposal instrument, live) */
.hx-proposal-instrument::after { content: ''; position: absolute; top: 0; right: 0; width: 9rem; height: 4.25rem;
  clip-path: polygon(45% 0, 100% 0, 100% 100%, 0 100%);
  background: linear-gradient(135deg, transparent 15%, rgba(113,37,202,0.045) 52%, rgba(187,111,246,0.025)); pointer-events: none; }
/* index.css:4456-4486: the same facet on .hx-task-execution-panel::after (9rem × 4.5rem), switched off on the task page by ProductSurfaces.module.css:29-31 */
```
A trapezoid of faint violet light clipped into the top-right corner. It is **the one texture that echoes the faceted lightning mark**. Flat version: the same polygon with `background: rgba(113,37,202,0.045)`, no gradient.

### D2. Flat clipped facets on violet buttons (rule-clean)
```css
/* index.css:2851-2872, fills from 3073-3079 */
.hx-proposal-submit::before { content: ''; position: absolute; z-index: -1; inset: 0 auto 0 17%; width: 23%;
  clip-path: polygon(36% 0, 100% 0, 64% 100%, 0 100%); background: rgba(186,111,246,0.085); pointer-events: none; }
.hx-proposal-submit::after { content: ''; position: absolute; z-index: -1; top: 0; bottom: 0; left: 35%; width: 8%;
  clip-path: polygon(56% 0, 100% 0, 44% 100%, 0 100%); background: rgba(231,197,255,0.032); pointer-events: none; }
/* index.css:3651-3662, the phone-menu "Post a task" */
.hx-app-post-task::before { … left: 19%; width: 22%; transform: skewX(-22deg); background: rgba(196,126,249,0.075); }
```
Two slanted parallelograms of flat, slightly lighter violet across the button face. No gradient, no blur, and they repeat the mark's slant. Visible in `ps-business-quote-crop.png` ("Submit proposal").

### D3. Radial corner wash ⚠ glow
```
index.css:3841-3846   .hx-proposal-instrument { background: radial-gradient(600px 280px at 100% 0%, rgba(117,39,202,0.055), transparent 67%), #17141d; … }
index.css:4430-4453   .hx-task-execution-panel { background: radial-gradient(660px 320px at 100% 0%, rgba(117,39,202,0.05), transparent 67%), #17141d; … }
BusinessProposals.tsx:155-162   hover-only: radial-gradient(circle at 100% 0%, rgba(124,58,237,0.12), transparent 34%)
```

### D4. Page atmosphere ⚠ gradient and glow
```
BusinessDashboard.tsx:643-672   two radial washes (84% 8%, violet 0.14; 12% 78%, 0.07); a −17° skewed beam
                                (linear-gradient(180deg, rgba(124,58,237,0.12) 0%, rgba(76,29,149,0.045) 68%, transparent));
                                a 1px ray rotated 17° (linear-gradient(180deg, transparent, rgba(167,139,250,0.14), transparent))
ProductSurfaces.module.css:78-92 .continuity::after: a "single lit facet": linear-gradient(104deg, transparent 63.9%, rgba(221,214,254,0.075) 64%,
                                rgba(196,181,253,0.02) 64.25%, transparent 64.6%) …, plus radial washes, masked out by 40% height
```
This is the canvas behind the cards (the diagonal streak in `dash/dashboard-1440.png`). It belongs to the page, not the cards, so it is out of scope for the three objects but listed for completeness.

## E. Accent marks

### E1. 2px stage bar beside the active step ⚠ gradient (a flat version works)
```css
/* index.css:2722-2730 */
.hx-quote-stage::before { content: ''; position: absolute; top: 1.85rem; left: 0; width: 2px; height: 2.65rem;
  background: linear-gradient(180deg, #7024d6, #a54ff1 62%, rgba(208,155,255,0.18)); }
/* index.css:2732-2740 */
.hx-quote-stage-index { padding-top: 0.35rem; padding-left: 0.6rem; font-family: 'Manrope', sans-serif; font-size: 0.66rem; line-height: 1; font-weight: 800; letter-spacing: 0.1em; color: #9250df; }
/* index.css:3866-3878, the selected schedule option */
.hx-schedule-row::before { background: linear-gradient(180deg, rgba(119,40,211,0.88), rgba(166,76,235,0.7), rgba(206,139,255,0.32)); }
/* BusinessTaskDetail.tsx:761-765, "Action available" */
<span aria-hidden="true" className="absolute bottom-0 left-0 top-0 w-px bg-gradient-to-b from-violet-500 via-violet-500/55 to-transparent" />
```
The "01 / 02" stage marks are a true sequence (Availability, then Your quote), so the numbering is earned.

### E2. Context rule (label ── status)
```css
/* index.css:8082-8092 */
.hx-detail-masthead-context-rule { width: 1.75rem; height: 1px; flex: none; background: linear-gradient(90deg, #7c3aed, #a855f7); }
```
Used on: "BUSINESS TASK ── ACCEPTED" above the task title (`ps-business-in-progress-1440.webp`). A flat `#7B1AFB` 28×1 rule gives the same effect.

### E3. Progress tracker ⚠ gradient on the done segments
```css
/* index.css:7860-7995 (condensed) */
.hx-detail-progress { display: grid; grid-template-columns: repeat(4, minmax(0,1fr)); gap: 0.7rem; margin-top: 1.65rem; }
.hx-detail-progress-track { display: flex; align-items: center; gap: 0.55rem; }
.hx-detail-progress-line { display: block; flex: 1; height: 2px; background: rgba(255,255,255,0.11); }
.hx-detail-progress-dot { width: 6px; height: 6px; border-radius: 999px; background: rgba(255,255,255,0.14); }
.hx-detail-progress-step[data-state='complete'] .hx-detail-progress-line,
.hx-detail-progress-step[data-state='current'] .hx-detail-progress-line { background: linear-gradient(90deg, #7024d6, #a34cf0); }
.hx-detail-progress-step[data-state='complete'] .hx-detail-progress-dot,
.hx-detail-progress-step[data-state='current'] .hx-detail-progress-dot { background: #a34cf0; }
.hx-detail-progress-step > p { margin-top: 0.65rem; font-size: 0.69rem; line-height: 1.3; font-weight: 600; }
```
It always sits in the tracker well (B2). K.1's `.life` tracker is close; the difference is the well around it and the 6px joint dots.

### E4. Tab underline ⚠ glow
```
BusinessDashboard.tsx:1416-1422   absolute inset-x-0 bottom-0 h-[2px] rounded-full … active: bg-[#7c3aed] shadow-[0_0_12px_rgba(124,58,237,0.40)]
```

## F. Data typography

### F1. Tracked caps micro-labels ⚠ conflicts with "no eyebrow labels in caps"
```
BusinessDashboard.tsx:1046      text-[10px] font-bold uppercase tracking-[0.11em] text-violet-300/85        (OPEN QUOTES, WORK PIPELINE …)
index.css:4576-4595             .hx-task-panel-eyebrow { font-size: 0.64rem; font-weight: 800; letter-spacing: 0.105em; text-transform: uppercase; color: rgba(239,236,243,0.52); }
index.css:5572-5590             .hx-task-control-label { font-size: 0.61rem; font-weight: 800; letter-spacing: 0.1em; text-transform: uppercase; color: rgba(239,236,243,0.48); }
index.css:8117-8124             .hx-detail-masthead-metric-label { font-size: 0.625rem; line-height: 1.25; font-weight: 800; letter-spacing: 0.095em; text-transform: uppercase; color: rgba(194,187,204,0.7); }
```
These labels are a big part of why the dashboard reads as "instrument". On the landing they are banned. The texture board uses sentence-case 13px labels in their place.

### F2. Numbers
```
BusinessDashboard.tsx:1049   mt-3 font-display text-3xl font-extrabold tracking-[-0.045em] text-white       (metric value: Manrope 800 30px, −1.35px, no tabular-nums)
index.css:2790-2803          .hx-money-value: Manrope 800, clamp(2.15rem, 3vw, 2.7rem) → 43.2px, letter-spacing −0.055em (computed −2.376px), no tabular-nums
index.css:2766-2775          .hx-money-instrument { display: flex; align-items: baseline; border-bottom: 1px solid rgba(255,255,255,0.24); }   (an underline field, no box)
ProviderOsDashboard.tsx:401  mt-1 font-display text-2xl font-extrabold tabular-nums tracking-[-0.04em] text-white
ProviderOsDashboard.tsx:630,828,872,1016,1023   text-xs … tabular-nums   (counts and estimates in lists)
Statements.module.css:20,25 / PaymentHistory.module.css:141   font-variant-numeric: tabular-nums   (money columns)
```
Tabular figures appear only in Provider OS and payment tables. The dashboard metric tiles don't use them.

### F3. Mono
```
tailwind.config.ts:69          mono: ['"JetBrains Mono"', 'ui-monospace', 'monospace']
ProviderOsDashboard.tsx:469    break-all font-mono text-xs leading-6 text-white/[0.72]        (invite link)
BusinessQuoteEstimate.tsx:95   … border-t border-white/[0.06] pt-3 font-mono text-[11px]       (fee breakdown)
```
**JetBrains Mono is never loaded.** The only `@font-face` is Manrope (`index.css:1-7`), so `font-mono` falls back to the system monospace. Mono is a minor texture here, limited to codes and links.

### F4. Status pills
```
BusinessDashboard.tsx:1528-1533   rounded-full border px-2 py-1 text-[10px] font-bold uppercase tracking-[0.05em]
                                   positive: border-emerald-400/20 bg-emerald-400/[0.07] text-emerald-300 · neutral: border-white/[0.09] bg-white/[0.045] text-white/65
BusinessProposals.tsx:249-251,276 inline-flex min-h-6 items-center rounded-full border px-2.5 text-[10px] font-extrabold uppercase tracking-[0.09em]
                                   pending: border-violet-300/20 bg-violet-300/[0.10] text-violet-200
```
Pills always have **both an edge and a fill** at the same hue: a 20% edge over a 7–10% fill. K.1's `.chip-lit` has a fill and no edge. Uppercase is ⚠ under the eyebrow rule if applied to labels; the board uses sentence case.

## G. Searched for, not found
- **Noise or grain:** none (no `feTurbulence`, noise image or grain). **Dot patterns:** none.
- **Grid pattern:** a 48px line grid utility exists (`index.css:40-50`, `.bg-role-grid`: `linear-gradient(var(--hx-visual-role-grid) 1px, transparent 1px), linear-gradient(90deg, …)`, `background-size: 48px 48px`) but nothing in `src/` uses it.
- **Glass in the dashboards:** only `backdrop-blur-sm` on the proposals list panel (`BusinessProposals.tsx:113`) ⚠. Provider OS explicitly avoids it.

---

## Conflicts with the landing rules (keep for the founder)
| Technique | Rule it breaks | Rule-clean alternative |
|---|---|---|
| A1 tonal diagonal panels | gradient fill on cards | Two flat tones (lighter cap, darker body, B1) carry most of the effect |
| B1 dossier cap gradient and light sheet | gradient | Flat cap tone plus hairline |
| D1 corner facet | gradient | The same clip-path polygon, flat `rgba(113,37,202,.045)` |
| D3 radial corner wash, E4 tab glow | glow | Drop them |
| D4 page beam and lit facet | gradient and glow | Out of scope (canvas, not cards) |
| E1 stage bar, E2 context rule, E3 tracker | gradient | Flat `#7B1AFB` 2px/1px |
| F1 caps micro-labels, F4 caps pills | caps eyebrows | Sentence case, 12–13px, weight 600 |
| B4 Provider OS frame gradients | gradient (1.8% and 2.5%, invisible) | Drop them; the structure is the texture |
| Sign-in glass (see live.md) | glass, gradient, glow | Drop `backdrop-filter` (invisible on opaque cards); keep the rim, insets and drop |

## Ranking for the business card, How it works and services
1. **Nesting with edged wells** (B1, B2): a card made of strips, where each well is darker than its card and has its own 5–9% hairline.
2. **Hairline row dividers** (C1) inside cards in place of loose spacing. Facts, quote rows and events become ruled strips.
3. **Tight under-shadow** (A3) in place of the K.1 `--lift` halo.
4. **Tonal diagonal surface** (A1) ⚠: the largest single gain, if the founder unlocks it.
5. **Corner facet and flat button facets** (D1 flat, D2): the texture that matches the mark.
6. **Instrumented details**: icon well (B3), edge-plus-fill pills (F4), flat stage bar (E1), tabular money (F2).
