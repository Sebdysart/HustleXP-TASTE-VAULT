# Round E system: one dark page, enforced

Direction (settled in round D): dark page, violet from the crystal logo, the live AI intake demo in the hero, product UI over people photos. Round E keeps the direction and enforces the system. Every value on the page comes from this list; the measured counts are in the round E report.

## Surfaces (the mark's deep face, hue 252–262°)
| Token | Hex | Use |
|---|---|---|
| `--canvas` | `#07060B` | The page, every section, top to bottom |
| `--inset` | `#0D0B14` | Recessed screens inside a product surface: the chat log, the request summary, fact boxes |
| `--card` | `#15121B` | Every in-flow card: service cards, the three How it works tiles, the footer frame |
| `--raised` | `#1E1A28` | Every product surface: the chat, the sheet, the quote, the proof, the request, status cards over photos |
| `--line` | `rgba(255,255,255,.08)` | In-flow borders and dividers |
| `--line-strong` | `rgba(255,255,255,.14)` | Product-surface borders, outline buttons, the neutral chip, photo hairlines |

## Violet and lit
| Token | Hex | Use |
|---|---|---|
| `--violet` | `#7B1AFB` | The two inset fields (hero stage, business panel), the primary button, customer bubbles, done progress segments |
| `--violet-press` | `#6610E0` | Primary hover/pressed |
| `--lit` | `#B69CFF` | Lit = active: focus, text links, current step, selected, check marks |
| `--lit-tint` | `rgba(182,156,255,.14)` | Fill of the lit chip, the check circle, the selected row |

## Ink
`--ink #F5F4F2` titles and values · `--ink-muted #D1CCD5` body · `--ink-dim #B5AFBD` labels and captions · `--ink-quiet #8F899A` large text only.

## Shape: four radii
| Token | Value | Use |
|---|---|---|
| `--r-ctl` | 10 | Inside product UI: inset boxes, the photo inside a product card, the business avatar, the bubble's tail corner, the check circle (20px circle) |
| `--r-card` | 20 | Every card, product surface and photo |
| `--r-panel` | 28 | The two violet fields and the footer frame |
| `--r-pill` | 999 | Buttons, chips, the input, the composer, progress segments |

Border is 1px everywhere. One elevation for every product surface: `0 24px 48px -12px rgba(0,0,0,.55), 0 2px 6px rgba(0,0,0,.35)`. One overhang: a product surface that crosses a photo or field edge crosses it by `--hang: 24px` (hero only).

## Type: Manrope, seven sizes, three weights
| Size (1440) | Size (390) | Role | Weight |
|---|---|---|---|
| 88 | 44 | H1 (two lines) | 800, −0.035em |
| 48 | 32 | Section heads (one pattern: one line, no muted second line) | 800, −0.03em |
| 32 | 28 | Product totals (proportional lining figures) | 600, −0.02em |
| 20 | 18 | Titles (promises, services, tiles, FAQ questions) and the hero/business lead | 600 titles, 500 lead |
| 16 | 16 | Marketing body, buttons, nav, in-product titles | 500 body, 600 buttons and titles |
| 14 | 14 | Product UI text, captions, footer links, secondary buttons | 500, 600 emphasis |
| 12 | 12 | Labels, chips, progress captions, the page note | 600 labels, 500 note |

800 is used only by the H1 and section heads. Tabular figures only in aligned money columns (`.rows dd`); every display total is `lining-nums proportional-nums`.

## Components (one of each)
- **Primary button:** violet pill, 48 tall, 16/600 white. One per screen. On the violet business field it is white with violet text (the same button on violet, rules-ns rule 1).
- **Secondary button:** outline pill, 44 tall, 1px `--line-strong`, 14/600 ink. Example choices, More services. Pressed = `--lit` border + `--lit-tint`.
- **Text link:** 16/600 `--lit`, underline on hover. "Try the demo".
- **Chip:** 24 tall pill, 12/600. Neutral (1px `--line-strong`, `--ink-dim`): "Example", once, on the hero chat. Lit (`--lit-tint`, `--lit`): "Reviewed", "New request".
- **Check:** 20px `--lit-tint` circle, 12px `--lit` check, stroke 2.2. Pending state: the same circle with a `--line-strong` ring and a pulsing 6px dot.
- **Progress:** N pill segments, 4 tall, 3 gap; done `--violet`, current `--lit`, upcoming `rgba(255,255,255,.14)`; one 12/600 `--ink-dim` caption under it.
- **Card (in-flow):** `--card`, 1px `--line`, radius 20, padding 24 (20 on phones).
- **Product surface (floating card):** `--raised`, 1px `--line-strong`, the elevation, radius 20, padding 20 (16 on phones and for one-line status cards).

## Rhythm and motion
- Section spacing 120 (desktop) / 64 (phone). Head to content 40 / 28.
- Motion: `cubic-bezier(.2,0,0,1)` at 120/200/320 ms; heights and the sheet use `cubic-bezier(.3,0,.1,1)` at 320 ms; rows stagger 50 ms. Reduced motion shows the resting frame.

## Imagery
Six processed images, one grade (`grade.py`, `grade()`): exposure normalised to one midtone, a soft S-curve, shadows pulled to the canvas hue (black point lifted to `#141019`), highlights warmed 4%, chroma normalised to one level. Photos are never mirrored.

## Story and data
One job carries the page after the hero: **Assemble a 6 ft bookshelf**, a local assembly business, $90.00 + $6.75 HustleXP platform fee = **$96.75** before tax, **Sat, Dec 5, morning**, Bellevue 98004. The hero demo opens on the faucet (the photo is a plumber at the sink).

## New strings (not yet in the copy deck)
- Page note: "Examples show how HustleXP works; businesses and prices are illustrative." (hero, footer)
- Role labels: "Local plumbing business", "Local assembly business", "Local cleaning business"
- Chips: "Reviewed", "New request"; quote action "Choose this quote"; quote row "Sales tax · At checkout"; request row "Request ready"
- Service descriptors: "Beds, desks, shelves and dressers" · "Regular and deep cleans" · "Loading, unloading and heavy lifting" · "Mowing, edging and trimming" · "Walls, ceilings and trim" · "Holes, cracks and patches"
- Business card: "The customer wrote", "Send a quote"
- FAQ head: "Questions"; footer close: "What’s on your list?"

## Measured (round D vs round E, same script: `work-full-e/measure_e.py`, `?poster`, computed styles of visible elements)
| | D 1440 | E 1440 | D 390 | E 390 |
|---|---|---|---|---|
| Page height | 8,527 | 5,830 | 12,462 | 6,743 |
| Border radii | 7 (6, 12, 16, 20, 22, 28, pill) | 4 (10, 20, 28, pill) | 7 | 4 |
| Font sizes | 17 | 7 | 21 | 7 |
| Elements set in 800 | 79 | 9 (H1, 6 section heads, 2 wordmarks) | 76 | 9 |
| Button signatures | 13 | 7 = 2 styles (primary, secondary) + primary on violet + 2 states (selected, pressed) + send icon + skip link | 13 | 7 |
| Chip signatures | 3 | 2 (one chip, neutral and lit) | 3 | 2 |
| Check treatments | 5 | 1 | 5 | 1 |
| Progress implementations | 2 (3 in the teardown's count) | 1 | 3 | 1 |
| Floating-card paddings | 13 | 2 (20, 16) | 9 | 1 (16) |
| Quote-total sizes | 5 | 1 (32) | 4 | 1 (28) |
| Quote cards | 4 | 2 | 4 | 2 |
| "Describe your task" (DOM) | 8 | 3 | 7 | 3 |
| "Example" (visible) / "made up" / "Demo … Co." | 7 / 3 / 8 | 1 / 0 / 0 | 5 / 3 / 7 | 1 / 0 / 0 |
| Dates | Dec 5, Dec 5, Dec 6, Dec 4 | Dec 5, Dec 5 | | |
