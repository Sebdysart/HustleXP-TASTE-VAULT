---
tags: [hustlexp, design, kit-lab, references]
---
# Kit Lab 1: the Moov mega menu, then HustleXP's header menu

Stage 2 of the upgrade plan, on one reference (2026-11-20). I rebuilt `moov-mega-menu.png` in plain HTML and CSS until it matched, measured it, and translated it into HustleXP's desktop header menu and mobile sheet. These are study files only: nothing here ships, and the repo is unchanged. Open them: [Moov replica](kit-lab/1/moov-replica.html) · [HustleXP menu](kit-lab/1/hustlexp-menu.html) (the menu opens over today's Home page; its links are inert).

> **Use now:** the measurements in section 3 and the clone method (overlay and difference-check until under ~3% of pixels and 2px). The translation in section 2 was done in the same session as the clone, which is what the plan now splits apart; treat it as a sketch, not an approved component.

## 1. Replica fidelity

Inter Tight 600/500 and the closest Lucide icons, at the screenshot's 676×305. The card's circuit art is cropped from the screenshot as a placeholder. Five rounds of correction (tracking, size, icon offset, row pitch, stroke weight) brought it to **2.1% of pixels off by more than 40 levels**, with every title, description, label and icon edge within **2px** (target: 3% and about 2px). What still differs: four icons have no exact Lucide match (Accept, Payment links, Data Sync, Roadmap), the frosted background texture, and slightly heavier titles in the original, which come from it being downscaled.

![[kl1-replica-vs-reference.webp]]

50% overlay of reference and replica:

![[kl1-replica-overlay-50.webp]]

## 2. The HustleXP header menu

It opens from "Get help". The card is "Describe your task", with the crystal bolt in place of Moov's chip. Next to it are the nine real service groups from www.hustlexp.app/get-help → "Or browse services". A "For businesses" row sits under a hairline. Every link goes to a route that exists in `src/App.tsx`. Each description only names capabilities the live group lists, or scope terms from `capabilityScope.ts`. There is no frosted glass: the panel is solid night `#29272E` with a 1px night-elevated border, opening over a scrim at 82% canvas.

![[kl1-hx-menu-1440.webp]]

Reference and translation side by side, both at about 1×:

![[kl1-reference-vs-translation.webp]]

**States:** rest, hover (night-soft), keyboard focus (2px `#B69CFF` ring), pressed (night-elevated). Below that: keyboard focus on the card while the mouse is over "Painting".

![[kl1-hx-states.webp]]
![[kl1-hx-focus-hover-1440.webp]]

**Mobile (390)** is the same groups as a full-screen sheet with a stacked list. Every row is at least 60px tall, and every target is at least 44px. "Company" (About, Blog) is there because today's mobile menu has it. A sticky footer holds Sign in and the one violet "Post a task". The card is left out on mobile because the footer's primary does its job and a second bolt would sit right under the header's.

![[kl1-hx-sheet-390.webp]]

**Smaller widths:** from 1024 to 1279 the card column narrows to 184 and the columns stay aligned; at exactly 1024 a few descriptions wrap. Between 640 and 1023 the sheet uses two columns.

![[kl1-hx-1024-768.webp]]

**Checks (measured on rendered pixels):**
- Titles 11.6–13.4:1; descriptions 5.98:1 (on hover 5.98, pressed 5.03); group labels 4.85:1 at 1× and 6.9:1 at 2×; focus ring 6.45:1 on the panel. The footer button is white on `#7C3AED`, 5.7:1.
- Keyboard order: logo, Get help, card, nine services row by row, business row, then the rest of the nav. Escape closes and returns focus to the trigger. Tabbing out of the panel closes it, and so does clicking the scrim.
- On mobile the page behind the sheet is inert, scrolling is locked, and opening it from the keyboard focuses the first link.
- Under `prefers-reduced-motion` there are no transitions. Otherwise it opens in 200ms and closes in 120ms with `cubic-bezier(0.2,0,0,1)`, animating opacity and a 4px rise.

## 3. Measurements at real scale

Measured on the replica once it matched the screenshot. The screenshot is about 0.7× real size, so every 1× value is the screenshot value ÷ 0.7. The 0.7 itself is an estimate, so treat 1× values as ±5%.

| What | Screenshot (0.7×) | Real (1×) | Kit value |
|---|---|---|---|
| Item title | 10.5px, 600, line 13 | 15px, 600, line ~19 | 15 / 600 / line 20 |
| Item description | 8.7px, 500, line 11 | 12.4px, 500, line ~16 | 13 / 500 / line 18 |
| Group label | 9.3px, 500, sentence case, no tracking | 13.3px, 500 | 13 / 500, untracked |
| Title : description size | 1.21 | 1.21 | 1.15 (15:13, for legibility in Manrope) |
| Title cap top → description cap top | 13.5 | 19–20 | 20 |
| Row pitch | 41.6 | 59.4 | 60 (56 item + 4 gap) |
| Column pitch | 227 | 324 | card 281 + gap 40, then 3 equal columns |
| Icon | 14 box, ~1px line | 20 box, ~1.4px line | 20, Lucide stroke 1.5 |
| Icon inset in its column | 8 | 11.4 | 12 |
| Text inset from column start | 33 | 47 | 47 |
| Group label → first title (cap to cap) | 23 | 33 | 33 |
| Panel padding | 8 left, 11 top | 11.4, 15.7 | 16 |
| Featured card | 197×119, radius 8 | 281×170, radius 11.4 | 281 wide, radius 12 |
| Card text inset | 11 | 16 | 16 |
| Card bottom → next label cap top | 18 | 26 | 26 |
| Divider | 1px, 9 after the label | 1px, 13 after | 1px night-elevated, 13 after |

| Moov colour | Value | On | Contrast |
|---|---|---|---|
| Panel (frosted, varies) | `#272B2E` | page | — |
| Featured card | `#2C3234` | panel | 1.10:1, one quiet step |
| Item title | `#E3E4E4` | panel | 11.2:1 |
| Featured title | `#F4F4F4` | card | 11.8:1 |
| Description | `#888B8C` | panel | 4.16:1, below AA for small text |
| Group label | `#8D8E8E` | panel | 4.34:1, below AA for small text |
| Icon | `#7C8081` | panel | 3.58:1 |
| Divider | `#3D4142` | panel | 1.38:1 |

**Why it looks expensive.** The hierarchy is quiet. Each item has one bright thing, its title. The description, the label and the icon all sit in the same dim grey, so the eye goes from title to title and reads the grid at a glance. The group labels are small, sentence case and the same grey as the descriptions, so they organise the menu without competing with it. The rhythm repeats exactly: every row is 60px, every title-to-description gap is 20px, every text column starts 47px in, and the label-to-first-row gap is the same in both groups. Shape works the same way: there is one radius, one hairline divider, no shadows on items, and only one filled shape (the card), one small step lighter than the panel. Nothing in it is there for decoration. Every icon labels a product, and the only image is the product diagram. Moov's one trade-off is that its descriptions and labels fall just below AA (4.2–4.3:1). We can't copy that, so HustleXP keeps the hierarchy and raises the dim text to `#B5AFBD` (6.9:1). That makes our descriptions visibly brighter than Moov's.

## 4. Critique rounds

Each round was a fresh sub-agent that hadn't seen the work. It got the reference, today's header and the translation.
- **Round 1, no.** Problems: an empty logo tile, text colliding at 1024–1160, all services going to one URL, "maintenance" reading like mechanical repair, an empty cell in the business row, no primary action on mobile, the panel staying open after focus left it, and uneven mobile hairlines. Fixed: rows got a minimum height and small desktop got its own layout, Auto help now says "Mobile detailing, oil changes", the mobile sheet got a sticky Post a task, and I added focusout, inert and scroll lock, consistent hairlines and a new Cleaning icon. The bolt stayed because the brief asks for it; the routes are a React follow-up.
- **Round 2, almost.** Problems: the card was still a placeholder, the unmocked header-over-hero state and motion, the card dropped at small desktop, no tablet layout, three descriptions repeating their titles, and "job" vs "task". All fixed, and the business row now fills four columns, including Sign in, as the brief's example lists. Not taken: moving "For businesses" into its own panel, because the brief puts it in this menu.
- **Round 3, almost.** Problems: the card was still empty, columns drifted at 1024–1279, and the scrim was too light. Fixed: the bolt now sits on a 96px chip, the grid stays aligned with "Create an account", and the scrim went to 82%. The three-round limit was reached, so these fixes haven't been reviewed again.

## 5. Verdict: almost

At 1440 it holds up next to Moov: the same rhythm, type ratios and quiet hierarchy, a solid surface instead of frosted glass, real content, and every state and keyboard path working. Three things keep it from a yes:
- **The featured card is the weakest part.** A logo on a chip can't carry that slot the way Moov's product diagram does. If Sebastian allows it, the stronger card is a small static preview of the /get-help request card, the product as the picture.
- **The hierarchy is flatter than Moov's.** Our AA-safe descriptions are brighter than its descriptions.
- **The service links aren't wired yet.** All nine services land on the same Task Builder page until group deep links exist.

## 6. What it needs to become the React header menu

- **Component:** a `HeaderMenu` disclosure in `LandingNavbar` and `Navbar`. It is a button with `aria-expanded` and `aria-controls`, and the panel is rendered right after the button so focus order follows it. Use no `role=menu`. Close it on Escape (returning focus to the trigger), on focusout, on an outside click and on a route change. "Get help" becomes a button, so /get-help stays reachable through the card and "Post a task". Check for any analytics attached to the old link.
- **Data:** services come from `useServiceCatalog()` and `discoverableGroups()` instead of a hard-coded list. Descriptions and icons need an owner: a map keyed by group id in the frontend, or a description in the catalog presentation.
- **Deep links:** a group deep link, for example `/get-help/build?group=yard`, read by `TaskBuilderStart` as its `initialSelection`. This doesn't exist today, and it's needed before the grid can promise one destination per service.
- **Header state:** on Home the header switches to its solid state while the menu is open, with an 82% canvas scrim below it.
- **Mobile:** the sheet replaces `hx-app-mobile-menu`: page inert, scroll locked, first link focused, sticky footer with Sign in and Post a task, About and Blog kept, two columns from 640 to 1023.
- **Tokens:** add the kit values (row 56 + 4, icon inset 12, text inset 47, icon 20/1.5, card column 281 (184 at 1024–1279), gap 40, panel padding 16, radius 8 / 12 / 16, chip radius 22) to `index.css :root`. Reuse the existing night tokens; add no new colours. Hairlines are night-elevated, hover is night-soft and pressed is night-elevated.
- **Assets:** the bolt shows at 56px, so 2× screens need a source of at least 112px: `public/hustlexp-mark.png` or an SVG.
- **Tests:** keyboard order, Escape and focusout, `aria-expanded`, that every href exists in `App.tsx`, a reduced-motion pass, and before/after shots at 390, 768 and 1440.
