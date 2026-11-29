# Round H system: round G with the founder's six calls on it (rated 7/10)

Founder on G: "7/10, starting to come together, just not at reference-board caliber." Source: `/home/claude/north-star/work-full-h/` (`src.html`, `style.css`, `demo.js`, `build.py`, `encode.py`, `hiw.py`, `vcheck.py`). Everything not listed here is round G's (Archivo display, natural warm grade, live video, hero stage geometry, footer blend, FAQ, business panel).

## 1. Orb: inside the conversation only
- Removed from the chat header. The header is now "HustleXP" + the "Example" chip.
- The orb appears only where HustleXP is working inside a conversation: the hero chat's thinking row ("Reading your message", 24 px) and the How it works chat tile's thinking beat (below). Product gradient still annotated `avoid-ai-design-ignore: C1`.

## 2. No visible video controls
- Every video always plays (muted, looping or held, on screen only). The pause control is still in the DOM, 44 px, but `opacity: 0; pointer-events: none` unless it has `:focus-visible`: never seen at rest or on hover; a keyboard user tabbing onto it sees it (2 px #B69CFF ring) and can pause/play with Enter. Reduced motion: no download, poster only, no control (as G).
- The demo's header icon is gone. Its one control is a small underlined text button under the chat, on the note's line: "Replay example" once the script has finished; "Pause example" / "Play example" during the ~15 s it plays on load (kept for WCAG 2.2.2; it plays only in the two-column hero, elsewhere the chat rests finished and the link reads "Replay example").
- Residual: a mouse user without reduced motion has no visible way to stop the videos (the founder's call).

## 3. Nextdoor recommendations (real, word for word)
Source: `work-full-h/nextdoor/` screenshots of HustleXP's Nextdoor business page (29 recommendations). Quotes verified string-for-string against the brief by script; "hustlexp" and "everytime" kept as written.
- **Hero:** one sentence from Julie's recommendation under the area line, after a hairline: "The pricing was fair and transparent, and I appreciated how easy the whole process was." / Julie F., Union Hill / Recommended on Nextdoor. It sits in the empty lower-left of the 1440 hero, beside the quote card (a complete sentence, so no ellipsis).
- **Trust section:** the round F slot, rebuilt as a second row inside the trust panel (one panel: photo + promises, then the proof from neighbors). Head "29 recommendations on Nextdoor" + "What neighbors wrote on HustleXP's Nextdoor business page." Two raised cards, 7/5: Julie's full recommendation set like a letter (18 px) with the four tags she picked on Nextdoor as text chips (Great Service, Would Experience Again, Great Value, Top Quality; no stars, no rating); Dennis's two posts as a dated thread (19 Jun gutters, 2 Jul "once a month"), which shows the repeat use without us claiming it. Both cards end on the person on one line: an initial disc (no photos of private people), "First L., Neighborhood", "Recommended on Nextdoor, 19 Jun" / "Two recommendations on Nextdoor".

## 4. Hero clip recomposed (1200+)
The clip no longer runs behind the quote card: it ends 24 px under the card's top edge, so its frame is about 350 x 420 (near-square) instead of a 350 x 670 strip, and `object-position: 78% 0` frames the drill, the bracket and the shelf with his face at the left edge. When the quote is away (visitor typing) the clip extends to the full field again (320 ms). 960-1199 and phones unchanged (their frame is already wide: drill and bracket read).

## 5. How it works plays once on view
Each tile's product state plays once when 40% of it is on screen (opacity/position only, 280 ms per part):
- Ask: the messages arrive one by one (0, 0.65, 1.25, 1.85, 2.4 s), the orb's thinking row "Reading your message" (2.75-3.6 s), then "Got it. Here's your request." with the request row.
- Quote: the quote card arrives, then "Quote reviewed" lands under it (0.9 s).
- Done: the proof photo lands (scale 1.04 to 1), the Done step lights (0.7 s), "Confirm complete" lights as the next action (1.1 s, lit outline).
The markup is the final state; the script only holds parts back, so reduced motion, `?poster` and no script show the finished tiles. Frames: `work-full-h/shots/hiw-seq-1440.png`.

## 6. No dissolving loops
Frame-similarity search over every clip found no clean loop point (best end/start difference 5-20x a normal frame step), so:
| Clip | Round G | Round H | MP4 / WebM / poster |
|---|---|---|---|
| Hero TV (drill) | ping-pong 0.2-3.0 s | unchanged | 1044 / 448 / 47 KB |
| Hero faucet (arrive) | 0.6 s crossfade | plays once (6.0 s), holds on its last frame; the poster is that frame | 861 / 706 / 78 KB |
| Hero cleaning (walk-up) | 0.6 s crossfade | plays once, holds on its last frame (= poster) | 1541 / 1362 / 98 KB |
| People: pressure wash | crossfade (two figures at the seam) | ping-pong 0.1-1.6 s (the wand sweeps back and forth) | 576 / 488 / 103 KB |
| People: paint | crossfade | ping-pong 0.3-2.2 s (the roller goes up and comes down) | 291 / 185 / 64 KB |
A held clip does not restart when it scrolls off and back (`data-once` + `ended`); choosing the job again plays it again.

## New strings (round H; not yet in the copy deck)
"Replay example", "Pause example", "Play example"; "29 recommendations on Nextdoor"; "What neighbors wrote on HustleXP's Nextdoor business page."; "Recommended on Nextdoor", "Recommended on Nextdoor, 19 Jun", "Two recommendations on Nextdoor"; dates "19 Jun", "2 Jul"; names "Julie F., Union Hill", "Dennis W., Tam O Shanter West"; Nextdoor's tags "Great Service", "Would Experience Again", "Great Value", "Top Quality"; the three quotes (verbatim).

## Measured
- Scanner 0 (orb C1 and lit-state C2 annotated). Rendered contrast: 0 fails at 390 / 768 / 1024 / 1280 / 1440 (186-197 text runs each). Overlap checker 0 at every width 360-1440. Hero sweep 960-1440 in 20 px steps: no chat overflow, no chat/quote overlap. No 44 px misses (1440, 390). Focus ring on every control incl. the focus-only video control (`shots/vctl-focus.png`). No horizontal scroll at the five widths. Reduced motion: posters, still orb, finished chat, finished How it works tiles. No console errors.
- Page height: 6,749 (1440), 9,380 (390).
- Page weight (`weight.py`): 1.25 MB at load (1440 and 390), 2.34 MB after scrolling the whole page (was 3.09 MB: the ping-pong people clips are shorter). The faucet/cleaning clips load only if chosen.
