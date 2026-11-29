---
tags: [hustlexp, design, tokens, layout]
---
# Layout and Spacing

The rhythm every page follows, so different build sessions space things the same way. Values in **[repo]** exist today; **[proposed]** values are the system to build with until a north star or Sebastian changes them. [updated 2026-11-24: every value below was checked against `dev` at `a0c8dc7`; what the code does today is in the Code reconciliation section at the end]

## Breakpoints  [repo, Tailwind defaults]
`sm` 640 · `md` 768 · `lg` 1024 · `xl` 1280 (`2xl` 1536 also exists; nothing on the landing page uses it). Design and check at **390, 768 and 1440**. [updated 2026-11-24: `tailwind.config.ts` sets no `screens`, so these are the defaults. Hand-written CSS also uses 420, 720 and 980 px; new work uses only the Tailwind steps]

## Container  [repo]
`container-xp`: max-width 1280px, side padding 20px (base) / 32px (`sm`) / 40px (`lg`). The content box is 1200px at 1440. Use it for every section; nothing goes edge to edge except imagery that is meant to. [updated 2026-11-24: confirmed in `index.css:570`. No extra inner max-width: the footer's 1180px box (`Footer.tsx:91`) puts its left edge 10px off every other section]

## Spacing scale  [proposed]
4-based. Use only these: **4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 96, 128** px (Tailwind 1, 2, 3, 4, 5, 6, 8, 10, 12, 16, 24, 32). [updated 2026-11-24: 20 and 40 added. The table below already used them, and the code uses both for container and card padding]

| Use | 390 | 768 | 1440 |
|---|---|---|---|
| Between page sections | 64 | 96 | 128 |
| Section heading to its content | 32 | 40 | 48 |
| Heading to its supporting line | 12 | 16 | 16 |
| Supporting line to its button | 24 | 32 | 32 |
| Supporting line to a text link | 12 | 12 | 12 |
| Between cards in a grid | 12 | 16 | 24 |
| Card padding | 16 | 20 | 24 |
| List row height (menus, footer links) | 44 (tap) | 44 | 40 visual, 44 hit area |

"Between page sections" is the visible gap from the last thing in one section to the first thing in the next. Each section sets half of it as its own top and bottom padding: 32 / 48 / 64. Never stack two sections' full padding. [updated 2026-11-24: the rule did not say whether 64/96/128 was a gap or a padding. Today `.hx-landing-section` pads 64 / 64 / 86 on each side, so the gaps are 128 / 128 / 173] The text-link row is new. [updated 2026-11-24: the table had no row for a text link under a line, and the code uses 12]

Hero is the exception: it is as tall as its image needs (today min 640–680px). [updated 2026-11-24: confirmed in `Hero.tsx:314`. On phones the hero copy starts 224px below the header (`pt-56`), which leaves a band of blurred photo with nothing in it. See the list for Martin]

## Grid  [proposed]
- Desktop: 12 columns inside the container, 24px gutters. Common splits: 5/7 (text and visual), 4/8 (heading column and content), 4/4/4 (three items). [updated 2026-11-24: the code has no 12-column grid. The FAQ is `0.82fr / 1.18fr` with an 80px gap (459 / 661px, about 5/7, not 4/8). How it works is `0.72fr / 1.28fr` with a 20px gap. The 12-column grid stays the target]
- Tablet: 8 columns, 16px gutters. [updated 2026-11-24: today every landing section is one column until 1024. Nothing is designed for 768 yet]
- Phone: one column; two only for small tiles such as services.

## Measure and widths  [proposed]
- Headlines: max 14ch (the repo uses 13–14ch today). Supporting lines: max 34ch. Body and FAQ answers: max 60ch. [updated 2026-11-24: the hero line is 36ch and the How it works line is 48ch; FAQ answers are 56ch]
- Buttons size to their label (min 44px tall, 48px preferred). They're full width only on phones, and only for the one primary action. [updated 2026-11-24: the hero button is 52px and full width up to 320px on phones. The header's "Post a task" is 40px tall]

## Alignment  [proposed]
- **Left-aligned by default** on desktop; centre only the hero on phones (as today) and a closing band, if any.
- One left edge per section: heading, text and the first card start on the same line.
- Imagery bleeds or sits in the grid, never floating in between.

## Rhythm checks for every build
1. Measure the gaps in the screenshot against the table; anything off-scale is a bug.
2. One alignment edge per section.
3. There is no empty band taller than one section gap anywhere: the /get-help mobile gap was exactly this.

## Code reconciliation (2026-11-24)
Checked against `dev` at `a0c8dc7` (`/home/claude/wt-states`): `tailwind.config.ts`, `src/index.css`, `src/App.tsx`, `Home.tsx`, `Hero.tsx`, `HowItWorks.tsx`, `FAQ.tsx`, `Footer.tsx`, `ProductSurfaces.module.css`. Rendered values were measured with Playwright at 390, 768 and 1440. `src/App.css` is Vite starter CSS that nothing imports, so it was skipped.

**Recommendation key:** *change vault*: the vault was wrong or vague and is now fixed above. *Change code later*: the vault stands and the code moves in a later pass. Those items go on the list for Martin, not into the repo. *Both fine*: they match.

### Layout
| Token or rule | Vault | Code today (file:line) | Conflict | Recommendation |
|---|---|---|---|---|
| Breakpoints | 640 / 768 / 1024 / 1280 | Tailwind defaults (`tailwind.config.ts` has no `screens`); CSS also uses 420, 720 (footer, `index.css:3425`), 980 (`index.css:10810`) | Minor | Change vault (noted); change code later (footer 720 → 768) |
| Container | 1280 max; 20 / 32 / 40 padding | `index.css:570-572`, same; 1200px content box at 1440 | No | Both fine |
| Footer width | Container for every section | `Footer.tsx:65,91` `max-w-[1180px]`: left edge at 130px, every other section at 120px | Yes | Change code later |
| Spacing scale | 4…128, without 20 and 40 | 20 (`px-5`, `p-5`, `gap-5`) and 40 (`lg:px-10`, `mt-10`) used throughout | Yes (vault contradicted its own table) | Change vault (done) |
| Section rhythm | "64 / 96 / 128 between sections" | `.hx-landing-section` `padding-block: clamp(4rem, 6vw, 6rem)` (`index.css:586-588`): 64 / 64 / 86.4 per side, so the gaps are 128 / 128 / 173 | Yes | Change vault (defined as gap, padding 32 / 48 / 64); change code later |
| Heading to content | 32 / 40 / 48 | How it works: `pb-8` + 1px rule + `mt-10` = 73px at every width (`HowItWorks.tsx:114,143`); FAQ `gap-12` = 48 on phones (`FAQ.tsx:28`) | Yes | Change code later |
| Heading to supporting line | 12 / 16 / 16 | Hero 18 / 21 (`Hero.tsx:332`); FAQ 20 (`FAQ.tsx:39`); How it works 32 on phones (`HowItWorks.tsx:114`) | Yes | Change code later |
| Line to button | 24 / 32 / 32 | Hero 26 / 30 (`Hero.tsx:84`) | Yes, off the scale | Change code later |
| Line to text link | (no rule) | 12 (`HowItWorks.tsx:136`) | Underspecified | Change vault (row added: 12) |
| Card gap | 12 / 16 / 24 | 12 at every width between step cards (`HowItWorks.tsx:148`); 20 between steps and the showcase (`:143`) | Yes at 768 and 1440 | Change code later |
| Card padding | 16 / 20 / 24 | Step cards 20 at every width (`HowItWorks.tsx:163`); showcase 20 / 32 (`:258`) | Partly | Change code later |
| List row height | 44 tap; 40 visual + 44 hit on desktop | Footer links 34px on mouse (`index.css:3395`), 44 on touch (`index.css:10751-10770`); FAQ rows 84 (`FAQ.tsx:86`) | Yes on desktop | Change code later |
| Hero height | min 640–680 | `Hero.tsx:314` `min-h-[640px] lg:min-h-[680px]`; phone `pt-56` (224px) | No (height). The phone top padding leaves an empty band | Both fine; Martin to look at the phone padding |
| Desktop grid | 12 columns, 24 gutter; "FAQ 4/8 as today" | No 12-column grid. FAQ `0.82fr 1.18fr`, gap 80 (`FAQ.tsx:28`); How it works `0.72fr 1.28fr`, gap 32 / 20 (`HowItWorks.tsx:114,143`) | Yes; the "as today" claim was false | Change vault (done); change code later |
| Tablet grid | 8 columns, 16 gutter | One column below 1024 everywhere (`lg:` splits only) | Yes | Change code later, once 768 is designed |
| Headline measure | ≤ 14ch | 14ch (`Hero.tsx:327`, `HowItWorks.tsx:120`), 13ch (`FAQ.tsx:34`) | No | Both fine |
| Supporting-line measure | ≤ 34ch | Hero 36ch (`Hero.tsx:332`); How it works 48ch (`HowItWorks.tsx:129`); FAQ 34ch | Yes | Change code later |
| Body measure | ≤ 60ch | FAQ answers 56ch (`FAQ.tsx:139`); showcase line 52ch | No | Both fine |
| Button height | ≥ 44, 48 preferred | Hero button 52 (`index.css:10902`); header "Post a task" 40 (measured) | Yes for the header button | Change code later |
| Alignment | Left on desktop; hero centred on phones | `Hero.tsx:316` `text-center sm:text-left` | No | Both fine |
| Layers | 30 / 40 / 50 / 90 / 100 / 1000 | `index.css:10706-10711`, same | No | Both fine |

### Type
| Token or rule | Vault | Code today (file:line) | Conflict | Recommendation |
|---|---|---|---|---|
| `hero` | clamp(2.625rem, 4.5vw, 4rem), 1.12, −0.04em | Token defined (`tailwind.config.ts:72`) but used nowhere. The home H1 sets its own: clamp(2.5rem, 4.5vw, 3.75rem), 1.08, −0.038em (`Hero.tsx:327`); renders at 40 / 60px | Yes | Change code later (use `text-hero`) |
| Section headings | No role (`h2` is 21–26px) | clamp(2.2rem, 3.6–3.7vw, 3.4–3.5rem), line height 1.02, −0.045em (`HowItWorks.tsx:120`, `FAQ.tsx:34`); renders at 35 / 53px | Underspecified | Change vault (Type: section headings use `h1`); change code later |
| Body size | 16px minimum on phones | 14px (`text-sm`) on phones for step text, the FAQ intro and answers (`FAQ.tsx:39,139`, `HowItWorks.tsx` step bodies) | Yes | Change code later |
| Body line height | 1.55 | Hero line 1.6; `leading-relaxed` 1.625; FAQ answers `leading-7`, which is 2.0 at 14px (`FAQ.tsx:139`) | Yes | Change code later |
| Labels | 13px / 700, sentence case, untracked | 10–12px, uppercase, 0.1–0.16em (`Hero.tsx:321`, `HowItWorks.tsx:42-43,116`, `FAQ.tsx:30`, footer `index.css:3378-3386`) | Yes (tell SD4, known) | Change code later (pass 1 and 2) |
| Footer text | Body and label rules | Links 12.5px, headings 10.2px caps, meta 10.9px (`index.css:3358-3414`) | Yes | Change code later |

### Shape, depth and colour
| Token or rule | Vault | Code today (file:line) | Conflict | Recommendation |
|---|---|---|---|---|
| Radius | 6 / 7 / 10 / pill | Hero button 6 (`index.css:10907`); "Post a task" 8; step cards 14 (`HowItWorks.tsx:163`); showcase 20 (`:243`); inner cards 16 and 12; icon tiles 8–9; FAQ chevron a full circle | Yes | Change code later |
| Surfaces | Canvas `#07060B` → card `#15121B` → raised `#29272E` | `html` `#07060B` (`index.css:57`); shell `#08070D` (`ProductSurfaces.module.css:52`); footer `#0B0B10` (`index.css:3344`, again at `:3450`); step cards `#0B0A0F` / `#130F1C`; showcase `#09080D`; inner cards a `#15131C → #100E16` gradient (`HowItWorks.tsx:37`). `#15121B` appears once (`index.css:7457`) | Yes | Change code later |
| Borders | 1px white at 8% | Cards 8% (match); showcase 9%; dividers 10%, 11%, 20% (`FAQ.tsx:44`); footer 6.5% and 5.5% | Minor | Change code later |
| Shadows | None on cards; `shadow-soft` on floating things only | Step cards and showcase carry deep black shadows plus a 1px inset highlight (`HowItWorks.tsx:37,169,243`). `shadow-soft` is tuned for light pages (`tailwind.config.ts:83`) and doesn't show on black | Yes | Change code later; change vault (Shape and Depth notes the dark-shadow gap) |
| Text colours | ink, ink-muted, ink-dim tokens | Home uses `#F9F7FD`, `#FFF`, white at 25–85%, `#D0C9D8`, and footer `rgba(239,235,243,0.32–0.5)`. The night ink tokens are not used on Home | Yes | Change code later; change vault (Color adds a white-alpha floor) |
| Primary action | Flat `#7C3AED`, hover `#6D28D9` | Rest matches (`index.css:10908`) with a `#8B5CF6` border; hover fills with a near-black circle (`index.css:10920-10930`) | Yes on hover | Change code later |
| Violet as text | Never body text | "handled." in `#7C3AED` (`Hero.tsx:330`); eyebrows in `#8B5CF6`, `#A78BFA`, `#C4B5FD` | Yes | Change code later (pass 1) |
| Focus ring | 2px `#B69CFF` | `--hx-focus-ring` `#7C3AED` (`index.css:17`); hero button `#DDD6FE` (`index.css:11011`); demo link and steps `#7C3AED` (`HowItWorks.tsx:136,165`); FAQ `violet-400` (`FAQ.tsx:88`); nav `#8B5CF6` | Yes (five colours) | Change code later |
| Status colours on dark | Not specified | The `-text` variants are tuned for light pages | Underspecified | Change vault (Color: which status colours work on dark) |

### Motion
| Token or rule | Vault | Code today (file:line) | Conflict | Recommendation |
|---|---|---|---|---|
| Durations | 120 / 200 / 320; nothing over 400 | Buttons 150 (`index.css:660`); footer links 150; nav controls 180; FAQ 200 colour + 300 open (`FAQ.tsx:89,129`); steps 200; panel 320 (`HowItWorks.tsx:286`); progress line 420 (`:816`); 500 (`:446`); header 280; hero button 160 press / 650 fill / 800 label (`index.css:10895-10937`); hero crossfade 1200 every 8000 (`Hero.tsx:38-39`) | Yes | Change code later |
| Easing | One: cubic-bezier(0.2, 0, 0, 1) | (0.22, 1, 0.36, 1) in FAQ, How it works and buttons; (0.33, 1, 0.68, 1), the overshoot (0.34, 1.56, 0.64, 1) and (0, 0, 0.2, 1) on the hero button; (0.4, 0, 0.2, 1) on the hero photos; plain `ease` on the header | Yes | Change code later |
| Animated properties | Opacity and transform only | FAQ animates `grid-template-rows` (`FAQ.tsx:129`); hero arrows animate `left` / `right` (`index.css:10963,10968`); steps animate `box-shadow` (`HowItWorks.tsx:164`) | Yes | Change code later |
| Loops | None except the brand loops | `ShaderBackground` WebGL field behind How it works and FAQ (`Home.tsx:13`); hero photo rotation (`Hero.tsx:38`); the intake demo retypes in a loop (`HowItWorks.tsx:780`); pulsing caret (`:471`) | Yes | Change code later. The shader is a page background, so it is Martin's call (DESIGN → Keep) |
| Reduced motion | Nothing moves except focus | Global 0.01ms rule (`index.css:95-112`) works. `ShaderBackground.tsx` has no reduced-motion check. The hero keeps swapping photos every 8s without a fade (`Hero.tsx:176-182`) | Yes | Change code later |
| Things the vault says to remove | Lenis, kenburns, fade-up reveal, float-soft, xp-pulse, marquee | Lenis is no longer imported (only `package.json:22` and a comment at `index.css:58`). The keyframes are still defined (`tailwind.config.ts:91-133`) but no component uses them | Vault stale | Change vault (Motion updated); change code later (delete dead keyframes and the dependency) |

### Contrast (WCAG 2.x, measured)
**On rendered pixels, Home.** Text hidden, the background under each text box sampled, and the worst pixel taken. Needed: 4.5:1 for text under 24px (or under 18.7px bold), 3:1 for larger text and for focus rings. The shader moves, so the readings over it are one frame.

| Text | Colour | Sits on | Size | Worst ratio | Result |
|---|---|---|---|---|---|
| Hero headline | `#F9F7FD` | Hero photo + scrim | 40 / 60px | 9.0 (390), 12.8 (1440) | Pass |
| "handled." | `#7C3AED` | Hero photo | 40 / 60px | 1.9 (390), 2.5 (1440) | **Fail** (3:1) |
| Eyebrow "Local help, structured." | `#8B5CF6` | Hero photo | 12px | 2.1 (390), 3.6 (1440) | **Fail** |
| Hero line | `#D0C9D8` | Hero photo | 16 / 18px | 8.6 | Pass |
| Hero button label | `#FFF` | `#7C3AED` | 15px / 650 | 5.7 | Pass |
| Header links | white at 80% | Hero photo | 13px | 8.9 | Pass |
| "Sign in" | white at 68% | Hero photo | 13px | 4.6 | Pass, barely |
| How it works line | white at 60% | Shader | 16px | 4.6 (1440), 6.7 (390) | Pass, barely; a brighter shader frame can fail it |
| "Try the interactive demo" | `#B69CFF` | Shader | 14px | 6.7 | Pass |
| Active step text | white at 65% | `#130F1C` | 14px | 8.3 | Pass |
| Inactive step text | white at 45% | `#0B0A0F` | 14px | 4.50 | Pass at the limit |
| Inactive step labels | white at 40% | `#0B0A0F` | 11px caps | 3.8 | **Fail** |
| Step numbers 02, 03 | white at 25% | `#0B0A0F` | 28px | 2.2 | **Fail** (3:1) |
| Showcase labels ("Request summary", "Service") | white at 35% | `#09080D` – `#121018` | 10px caps | 3.1–3.2 | **Fail** |
| Showcase line | white at 50% | `#09080D` | 14px | 5.3 | Pass |
| FAQ intro | white at 50% | Shader | 14 / 16px | 5.3 | Pass |
| FAQ questions | `#FFF` | Shader | 16 / 18px | 11.0 | Pass |
| FAQ answers | white at 52% | Shader | 14 / 15px | about 5.7 on dark frames | Pass |
| Footer description and links | `rgba(239,235,243,0.5)` | `#0B0B10` | 12.5px | 4.7 | Pass |
| Footer "Based in Redmond, WA" | same at 32% | `#0B0B10` | 11.5px | 2.6 | **Fail** |
| Footer legal row | same at 43% | `#0B0B10` | 10.9px | 3.7 | **Fail** |

**Every token text colour on every dark surface** (computed). The ones under 4.5 can't be used for small text on that surface.

| Text | canvas `#07060B` | shell `#08070D` | `#0B0A14` | footer `#0B0B10` | card `#15121B` | raised `#29272E` | on signal `#7C3AED` | on hover `#6D28D9` |
|---|---|---|---|---|---|---|---|---|
| ink `#F5F4F2` | 18.4 | 18.3 | 17.9 | 17.9 | 16.8 | 13.4 | 5.2 | 6.5 |
| ink-muted `#D1CCD5` | 12.8 | 12.7 | 12.5 | 12.4 | 11.7 | 9.3 | 3.6 | 4.5 |
| ink-dim `#B5AFBD` | 9.5 | 9.4 | 9.2 | 9.2 | 8.7 | 6.9 | 2.7 | 3.3 |
| white `#FFFFFF` | 20.2 | 20.1 | 19.7 | 19.6 | 18.5 | 14.7 | 5.7 | 7.1 |
| link `#B69CFF` | 8.8 | 8.8 | 8.6 | 8.6 | 8.1 | 6.5 | 2.5 | 3.1 |
| brand `#A855F7` | 5.1 | 5.1 | 5.0 | 5.0 | 4.7 | 3.7 | 1.4 | 1.8 |
| signal `#7C3AED` | 3.5 | 3.5 | 3.5 | 3.4 | 3.2 | 2.6 | — | — |
| success `#12B76A` | 7.7 | 7.7 | 7.5 | 7.5 | 7.1 | 5.6 | 2.2 | 2.7 |
| warning `#F79009` | 8.6 | 8.6 | 8.4 | 8.4 | 7.9 | 6.3 | 2.4 | 3.0 |
| info `#2E90FA` | 6.2 | 6.2 | 6.1 | 6.1 | 5.7 | 4.6 | 1.8 | 2.2 |
| danger `#C72D3A` | 3.7 | 3.7 | 3.6 | 3.6 | 3.4 | 2.7 | 1.0 | 1.3 |
| hustle `#FF7A1A` | 7.7 | 7.7 | 7.5 | 7.5 | 7.1 | 5.7 | 2.2 | 2.7 |
| success-text `#047A4E` | 3.7 | 3.7 | 3.7 | 3.6 | 3.4 | 2.7 | — | — |
| hustle-text `#B45309` | 4.0 | 4.0 | 3.9 | 3.9 | 3.7 | 2.9 | — | — |

The step cards (`#0B0A0F`, `#130F1C`) read within 0.2 of the card column. Focus rings need 3:1: `#B69CFF` passes on every dark surface (6.5 or more). `#7C3AED`, today's `--hx-focus-ring`, gets 3.5 on the canvas but 2.6 on raised, so it fails there.

**Light workspace** (computed). On `#F5F4F2` / `#FAFAF8` / `#EEEDEA`: ink 13.4 / 14.1 / 12.6; ink-muted `#646168` 5.5 / 5.8 / 5.2; ink-dim `#716D75` 4.6 / 4.9 / **4.3**; `xp.text` 7.4 / 7.7 / 6.9; success-text 4.9 / 5.2 / 4.6; hustle-text 4.6 / 4.8 / **4.3**. Ink-dim and hustle-text fail on `surface-muted`.

Related: [[Type]] · [[Shape and Depth]] · [[Quality Scorecard]] · [[Kit Lab 1]] (the Moov menu measurements)
