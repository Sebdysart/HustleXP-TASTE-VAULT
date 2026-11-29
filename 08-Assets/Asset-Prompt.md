---
tags: [hustlexp, design, assets]
---
# Asset Prompt (template, last used for round 4 on 2026-11-19)

> **Reuse:** copy the block below into a fresh session. Keep the brand constants, trust rules and review steps; replace "The assets" with only the families you need; pull the latest lessons from [[Approved Assets]] → Prompt lessons first. Higgsfield blocks automated browsers, so image runs go through Sebastian's own Chrome.

Paste-ready prompt for a fresh Claude session. Runs **before** any upgrade pass. Sebastian and Martin will adapt the code to whatever is kept here, so quality beats quantity: generate variants, keep only the best.

---

You are generating the visual assets for the HustleXP website upgrade. The site keeps its identity: a near-black canvas, electric violet, and a faceted crystal bolt logo. The code will be changed to match the assets you keep, so every kept asset must look like it was made for this brand. The bar is Uber, DoorDash and Moov in polish, with a strong sense of trust. Do not touch any code repo.

## Read first
- Project docs `claude/DESIGN.md` (v3) and `claude/taste-vault.md`.
- Vault (public): https://claude.ai/artifact/LGLutoFLphg7mAkReeAAZs → "Before and After" (every current page) and "Approved Assets" (what is approved, what needs a fix, and the prompt lessons).
- Brand refs to upload as image references: `public/hustlexp-mark.png` (logo), `public/brand/generated/night-sky-eastside-v2-21x9.webp`, three of `public/brand/characters/*.webp`, two of `public/photos/hero-rotation/*.webp` (repo `Sebdysart/hustleXPsiteFINAL`, branch `design/contract-20261119`, read access is enough).

## Tooling
Higgsfield. Check `balance` through the Higgsfield connection first. If it has no credits or the models below aren't available through it, use the built-in browser, where Higgsfield is already signed in (images: https://higgsfield.ai/image/nano-banana-pro, video: https://higgsfield.ai/create/video). Spend no money without Sebastian's OK; if the plan runs out, stop and report what's left.
- **Images with text (UI targets):** GPT Image (best text rendering).
- **Photos with people:** Nano Banana Pro first (Soul 2.0 printed fake brands on 5 of 7 shirts in round 2).
- **3D objects and characters:** Nano Banana Pro or GPT Image with the references; transparent background where offered.
- **Video:** Seedance 2.0, 720p, audio off.
Make 2–4 variants of each item, keep the best one (or none).

## Brand constants (paste into prompts where noted)
Canvas #07060B (near-black with a faint violet cast) · raised surface #29272E · text #F5F4F2 · primary violet #7C3AED · lavender link/focus #B69CFF · logo crystal violets #4800F0, #3000D8, #6000F0, #9030F0 with lavender highlights · typeface Manrope (headlines extra-bold, tight tracking) · corners 12–16px · flat fills, no gradients, no glow, no glass.

## Trust rules (reject anything that breaks them)
- A generated person is never presented as a real provider or customer: no names, quotes, ratings, stars, reviews or profile cards next to a generated face.
- No text, logos, patches or prints on generated clothing; no real brand names anywhere. Workwear brand marks count: the square Carhartt-style patch on a chest, pocket or back pocket, tool wordmarks (Makita, DeWalt), vehicle badges. Look for them at full size before keeping an image.
- UI targets use only labels that exist in the product. Before writing a UI prompt, pull the real strings from the repo (`grep` in `src/` for the screen's component). Verified in the live bundle (2026-11-20): "What can we help you with?", "Accept and Continue", "Select proposal", "Quote before tax", "HustleXP platform fee", "Quote total", "View progress", "Waiting for quotes". Anything else must be found in the code first. Never "payout" in customer copy; no guarantees, insurance claims, response times or ratings unless the repo has them.
- Sample figures in UI targets are obviously sample (e.g. $180.00) and never shipped as images.
- Reject: wrong hands, warped tools, garbled text, plastic skin, extra fingers, misspelled UI, glows, gradient blobs, sparkles.

## The assets (page → slot → prompt)

### A. Crystal bolt, 3D (404, sign-in, loading, empty states, OG image) · 4 images
Reference: the logo. "The exact faceted crystal lightning bolt from the reference logo, rendered as a physical 3D object made of cut violet crystal, same silhouette and facet layout, colours #4800F0 / #3000D8 / #6000F0 / #9030F0 with lavender edge highlights. Studio lighting, one soft key light from the upper left, a subtle rim light. [VIEW]. Transparent background (or plain #07060B). No glow halo, no sparkles, no particles, no text."
- VIEW: front, centred, fills 70% · three-quarter view, slight upward angle · lying on a dark matte surface with a soft contact shadow, 16:9 wide with empty space on the left · close-up crop of the facets, 1:1.

### B. Home hero rotation · 6 photos, 16:9, 2K
Replaces the current rotation; retire the two automotive photos (mechanical repair is withdrawn). Every photo needs dark negative space in the left 40% for the headline. Ask for a natural dark foreground on the left (trees, a wall, a doorway in shadow), not "the left 40% is near-black": that wording produced hard black panels in round 4.
Style block (first, every time): "Every piece of clothing is plain solid fabric with no text, letters, logos, patches or prints. Cinematic documentary photograph, 35mm, Pacific Northwest Eastside suburb (Redmond, Kirkland, Sammamish), dusk blue hour with warm interior light spilling out, low-key exposure, deep natural shadows on the left side of the frame, subject on the right third. Real skin texture, real wear on tools and clothes, accurate hands, unposed. Muted true colour, no filters, no glow, no bokeh balls."
Subjects:
1. A pro mounting a flat-screen TV (blank dark screen) on a living-room wall, drill in hand, homeowner's hand pointing into frame.
2. Two movers carrying a grey sofa out of a craftsman front door, porch light on, wet steps.
3. A yard pro raking wet maple leaves into brown paper yard-waste bags, fir trees, light drizzle, garage light on.
4. A cleaner wiping a kitchen island under pendant lights, evening window behind.
5. A painter rolling a pale wall in an empty room lit by a work light.
6. A handyman assembling a dresser on a living-room floor, allen key in hand, lamp light.

### C. For businesses / sign-up (`/sign-in?flow=business`, business onboarding) · 3 photos, 3:4 and 16:9
Same style block, but daylight is allowed. A small-business owner reviewing a job on a phone in a tidy garage workshop · a two-person crew loading tools into a plain unbranded truck bed (vehicle parked, no driving) · a pro and a homeowner on a driveway after a job, pro showing a clipboard, both faces clearly visible, relaxed.

### D. About · 2 photos, 21:9
Eastside place photography, no people: a quiet Redmond street of craftsman homes at blue hour, porch lights on · a tidy garage workbench with well-used tools, evening light. Low-key, dark left side.

### E. Service group characters · only the missing ones, 1:1, transparent
Upload 3 existing characters. "A new character in exactly the same 3D clay style, proportions, lighting, scale and outfit system as the references: a friendly local tradesperson in a charcoal work shirt with a small violet (#7C3AED) accent, full body, standing, three-quarter view, holding [TOOL]. Transparent background. No text, no logos, no glow."
First list the service groups on https://www.hustlexp.app/get-help → "Or browse services". Make a character for each group that shows a wrench icon instead of a character. Likely tools: pruning saw + coiled rope (tree), wood plank + tape measure (carpentry), drywall knife (drywall), flooring planks (flooring), TV bracket + drill (mounting), spray bottle + polishing pad (detailing). Retire courier and mechanic.

### F. Product empty states · 6 objects, 1:1, transparent
Style: "Single 3D object in the same clay style as the reference characters, chunky, matte, soft studio light from the upper left, gentle contact shadow. Charcoal, warm grey and off-white, with violet #7C3AED on ONE part: [PART]. Transparent background. No text, no glow, no sparkles."
- No drafts yet: a clipboard with a blank checklist (part: the clip)
- No messages: two overlapping speech bubbles (part: the front bubble)
- No tasks: a toolbox, closed (part: the latch)
- Support: a folded paper ticket (part: a punched corner)
- Payments: a closed card reader (part: the screen bezel)
- Provider OS clients: a small rolodex (part: one tab)

### G. UI targets (design targets to code against, never shipped as images) · GPT Image, 2–3 variants each
Frame: "High-fidelity product UI design, flat and crisp like a Figma export, dark theme. Canvas #07060B, cards #29272E with a 1px #3A3740 border, text #F5F4F2, secondary text #A8A4B0, one primary button in flat violet #7C3AED with white text, links #B69CFF, Manrope typeface, 12–16px corners, generous spacing, clear hierarchy. No gradients, no glow, no glassmorphism, no emoji, no decorative icons, no stars or ratings. All text spelled exactly as given: [COPY]." Sizes: mobile 3:4 (one 390px-wide phone screen, no device frame) and desktop 16:9.
1. **Get help entry** (mobile + desktop): headline "What can we help you with?", one large composer with placeholder "For example, assemble a dresser and clean the living room", send button, then service groups as a tidy grid with the clay characters. No eyebrow labels.
2. **Live request card** (desktop, card only): built from what the person typed: service group, the task in their words, Redmond. No status word unless the code has one; no price, no date, no provider.
3. **Intake conversation** (mobile + desktop): the person's message bubble, the assistant's question, quick-reply chips, composer at the bottom, a compact progress panel ("View progress") on desktop.
4. **Quote review** (mobile): business name "Sample Handyman Co.", scope summary, "Quote before tax $180.00", "HustleXP platform fee $18.00", "Quote total" line, one primary button "Accept and Continue".
5. **Task status** (mobile): a vertical timeline Quoted → Accepted → Scheduled → In progress → Completed → Paid, current step Scheduled, with the appointment window as sample text.
6. **Customer dashboard** (desktop): drafts and tasks lists with status pills (labels above), one empty-state section using object F.
7. **Business dashboard / proposals** (desktop): incoming requests as rows with service, area, status pill, "Needs action" count.
8. **Provider OS** (desktop): client list + one client's tasks with quote status.
9. **Ops queue** (desktop): dense table of drafts with status pills and a detail side panel. Density over decoration.

### H. Motion · Seedance 2.0, 5s, 720p, audio off
1. Night sky loop (start image: kept 21:9 sky): "Locked-off camera, no movement. The sky stays exactly as in the image. A few stars twinkle softly; once, a faint thin streak falls slowly. The lake shimmers very slightly. Seamless loop. No new objects, no colour shift, no zoom."
2. Bolt turntable (start image: A front view): "The crystal bolt rotates slowly 30° and back on its vertical axis, light catching the facets. Locked camera, no particles, no glow, seamless loop."

## Review and delivery
1. For each item, look at every variant at full size and mark keep / fix (inpaint, with what) / reject (why) against the trust rules and the brand constants. Inpaint near-misses (Nano Banana Pro Inpaint, "plain fabric, no print") rather than rerolling good images.
2. The vault is the public artifact (slug 9c020ff0-9196-4ef2-9ac2-89e96dc5770e); you add to it in patch mode. Read its `tree.json` with the artifact file tools first: it lists `notes`, `images` and `urls` (vault path → served path, spaces become `-`). Image embeds in notes are `![[file-name.webp]]` and resolve by file name, so names must be unique.
3. Prepare kept files as `.webp` (photos 2560px wide, quality 80; transparent items as PNG plus webp), named `r4-<family>-<slot>-v<n>`, served under `assets/round-4/<A-H>/`.
4. Add the results to note `08-Assets/Approved Assets.md` (served `08-Assets/Approved-Assets.md`): a table of file · page and slot · model · prompt used · verdict and reason; embeds per family; a "Needs Sebastian" list (anything with faces, anything borderline on trust).
5. Add the note and images to `tree.json` (`notes`, `images`, `urls`), then publish only the new files plus `tree.json` with `publish_files` (patch mode, base_version from `get_artifact`, shared_live "public", artifact_title "HustleXP Taste Vault"). Open the vault and check the note renders.
6. Report: kept / fixed / rejected counts per family, credits used, the "Needs Sebastian" list, and what to generate next. Do not add assets to the repo; Sebastian picks first.
