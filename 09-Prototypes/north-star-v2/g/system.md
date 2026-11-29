# Round G system: round F, with the founder's six calls on F (rated 6.7)

Founder on F: "Archivo looks best, the images look weird, they looked better before. The footer shouldn't be separated like that, it should fade/blend into the page. These heroes should be live videos, and the AI intake demo should show the animated AI orb/mascot in the demo." Plus the hero stage breaking at 980–1000 px. Source: `/home/claude/north-star/work-full-g/` (`src.html`, `style.css`, `demo.js`, `build.py`, `grade_g.py`, `encode.py`, `warm.cube`). Everything not listed here is round F's (tokens, quote identity, trust split with proof chips, How it works bento, business panel, FAQ with the 7.5% fee and first-job offer, the hidden Nextdoor slot).

## Type
- **Display: Archivo at 75% width, 800** (the founder's pick from `f/type-options.webp`). SIL OFL 1.1 (`fonts/OFL-archivo.txt`). Local file `fonts/archivo-condensed-75.woff2`: the @fontsource-variable/archivo 5.3.0 latin file, pinned with fontTools to wdth 75 and wght 700–800 (24 KB, was 90 KB). H1, section heads and the wordmark only; Manrope for everything else.
- Tracking: H1 −0.004em with word-spacing +0.05em; section heads 0 / +0.04em (condensed 800 needs air, not negative tracking). At 88 px no two letters touch (`work-full-g/shots/h1-zoom.png`, 2x).
- H1 is two lines at every width from 960 to 1440 (88 px ≥1400, 80 px 1280–1399, 72 px 1200–1279, 80 px stacked 960–1199).

## Imagery: back to natural
Side by side (`work-full-g/tmp/cmp-grade.png`: original | E | F), the originals read best; E's grade still cut chroma to ×0.70 and F's flattened everything. Round G uses the **original approved assets with one light warm grade** (`grade_g.py: warm()`): mids and highlights +3.5% red / −4.5% blue, saturation untouched, the black point lifted to the canvas hue #0B0910. The same function is baked into a 33³ LUT (`warm.cube`) and applied to every video with ffmpeg `lut3d`, so photos and clips match. Files: `trust-g.webp`, `biz-g.webp`, `proof-g.webp` (≤300 KB).

## Live video
| Slot | Clip (approved, `assets/footer-montage/`) | Frame | Loop | MP4 / WebM / poster |
|---|---|---|---|---|
| Hero, default "Mount a TV" | drill (blurred label, approved) | 4:3 crop, 1280×960 | ping-pong of the steady drilling stretch 0.2–3.0 s (he stands and turns after 3.1 s, which a dissolve would ghost) | 1044 / 448 / 47 KB |
| Hero, "Fix a faucet" | arrive (a man takes his tool bag from the truck) | 960×720 | 0.6 s end-into-start crossfade | 975 / 741 / 84 KB |
| Hero, "Clean before guests" | walk-up (vacuum and cleaning caddy) | 960×720 | crossfade | 1525 / 1354 / 106 KB |
| People band, wide | pressure wash | 1440×810 | crossfade | 1016 / 1000 / 107 KB |
| People band, narrow | paint | 1280×720 | crossfade | 517 / 411 / 63 KB |

H.264 high, yuv420p, +faststart, no audio, tagged BT.709; VP9 WebM (served first). All under 2.5 MB, posters under 120 KB. The fence clip is not used. The drill is in the hero, so How it works keeps the bookshelf proof photo.
- Behaviour: `autoplay muted loop playsinline`, poster first. JS takes over playback: a video plays only while ≥20% on screen (IntersectionObserver); the people-band sources are attached only when they first come on screen. A 44 px pause control (dark disc, top right of each video). Reduced motion: sources removed before download, poster only, no control. No layout shift: the frame has the size, the video covers it.
- Choosing a job swaps the hero clip: the new video fades in over the old one once its first frame is decoded (320 ms).

## The orb (product UI, the one gradient exception)
Copied exactly from the product (`wt-states src/index.css .hx-orb`, `IntakeOrb.tsx`): lit violet sphere, rim light, sheen, two eyes that blink and read side to side, breathing. Used as the product uses it:
- **Thinking row:** 24 px orb + "Reading your message" (replaces round F's three dots; the product's text shimmer is left out because it is gradient text).
- **Identity:** 28 px orb beside "HustleXP" in the chat header. It holds still at rest and comes alive only while HustleXP works on a message (no ambient loop). Every orb pauses with the example (pause, hover, off screen); reduced motion keeps it still.
- Scanner: the orb's radial gradient is annotated `avoid-ai-design-ignore: C1` with the reason; the scanner reports 0.

## Hero stage
- The **video fills the violet field** (inset 24 on every side). The quote sheet hangs over its lower part. When the sheet is away (the visitor typing their own words) the whole clip shows: the field is never an empty violet area.
- **960–1199:** the stage spans the column (chat 360 left, video filling the field, a 400 px quote over the video's lower right), no centred island. The copy grid puts the examples beside the lead and the offer beside the input.
- **Autoplay only where it can be watched:** the script plays on load only when ≥60% of the stage is on screen (the two-column hero). Elsewhere the chat loads on its finished state and Replay plays it, so nobody arrives at a half-empty chat.
- **The hero input drives the chat only where the chat is beside it (≥1200).** Below that, typing up top leaves the example alone and Enter goes straight to /get-help with the words kept (sessionStorage `hx-intake-draft`, as before).
- Checked at every width 960–1440 in 20 px steps (`work-full-g/shots/s2-sweep.png`): no chat overflow, no chat/sheet overlap, no horizontal scroll.

## Chat resting state
No "Show N earlier messages" divider. The default job (TV, from `scenarios.ts` id "tv", word for word) rests on the whole exchange: the request, HustleXP's question, the answer, "Got it. Here's your request." and the request card, beside the reviewed quote ("Quote chosen · Payment comes next"). Panels are sized so it fits (desktop chat ≥530 px, phone 640, 600–959 px 660). For longer jobs the chat rests with its end in view and earlier messages under the top fade.

## Footer
No frame, card, border or radius. The night scene runs full width (`clamp(560px, 42.6vw, 720px)`), masked: transparent at the top (the page dissolves into the sky), solid through the sky and treeline, fading through the lake to the canvas. The closing headline and input sit in the sky; the link block is pulled up 132 px (96 on phones) onto the dark water below the treeline. Rendered contrast on every link passes.

## New strings (round G; not yet in the copy deck)
- Chip "Mount a TV" (replaces "Assemble a bookshelf" in the hero; How it works and the business card still tell the bookshelf job).
- TV job (product scenario "tv", word for word): "I want my 55 inch TV mounted on the living room wall." / "What is the wall made of, and do you already have a wall mount?" / "It's drywall, and I bought a tilting mount for it." Request rows Job / Room / Wall / Materials: "Mount a 55-inch TV" → "Mount a 55-inch TV on drywall", "Living room", "Drywall", "Tilting wall mount (you supply)". Request card "Mount a 55-inch TV on drywall" / "Living room. Find the studs and mount the TV level."
- Quote: "Sammamish mounting business" (SM), "Mount on the studs with your tilting mount", $110.00 + $8.25 fee = $118.25 (7.5%, the product's numbers), "Sat, Dec 5, afternoon".
- Video controls: "Pause the video" / "Play the video". Video labels: "A man drills a shelf bracket into a living room wall", "A man carries a tool bag from his truck to a house", "A woman carries a vacuum and cleaning supplies up to a house", "A woman pressure-washes a mossy driveway in front of a house", "A painter rolls paint onto a living room wall above a covered sofa".

## Measured
- Hygiene at 390 / 768 / 1024 / 1280 / 1440: scanner 0; rendered contrast 0 fails (164–175 text runs each); overlap checker 0 at every width 360–1440 (40 px steps); no 44 px target misses; focus ring on every control including the video controls; no horizontal scroll; reduced motion = posters, still orb, final chat frame; no console errors.
- Page height: 6,169 (1440), 8,088 (390).
- Page weight (bytes fetched, `weight.py`): **1.36 MB at load at 1440 (1.24 MB at 390), 3.09 MB after scrolling the whole page.** The two other hero clips load only if their chip is chosen. The 385 KB shared logo PNG is replaced by a 9 KB local copy (`mark.png`).
