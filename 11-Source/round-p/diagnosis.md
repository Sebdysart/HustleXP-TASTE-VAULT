# Round P diagnosis: the hero demo card as a visitor sees it

Round O (the O2 fix pass, Nextdoor Merged) was recorded before any change. Round P was then recorded with the same runs and measured the same way. Each glitch below has its time, a frame grab and its status after round P.

## How it was recorded
- **Build.** `north-star-v2/o/index.html`, in Chrome (google-chrome through Playwright) at 1440×900 and 390×844.
- **Frames.** A CDP screencast keeps every compositor frame Chrome sends, with Chrome's own timestamps.
  - Chrome sends a frame only when something on screen changes, so the rate varies: 37–47 fps while the card animates, 25 fps on an idle phone first load.
  - Each run's `clip.mp4` is rebuilt at 60 fps from those timestamps.
- **Probe.** An in-page probe runs on every requestAnimationFrame (56–60 Hz). For each frame it records:
  - the stage and the current step;
  - each stage layer's opacity, and what of it shows (its opacity times its most visible row);
  - each layer's lift and visibility;
  - the chat log and the composer;
  - both labels of the action buttons;
  - the hero videos;
  - the card's box and the page scroll;
  - every running animation in the card, with its properties, duration, delay and easing.
- **Performance.** PerformanceObserver records long animation frames, long tasks and layout shifts.
  - For frame timing there is also a pass with the probe and the screencast off, run twice per build.
  - Those timings are a 2-core box with software rendering, so they compare builds; they are not a phone.
- **Probe artefact.** An animation that has just started reads as its end value for one probe sample, though the painted frame already shows its first keyframe (checked against the screencast). These one-sample excursions are dropped: 2 samples in round O, 8 in round P.
- **Runs, both widths.**
  - autoplay through all four stages for each job (gutters, TV, faucet, cleaning);
  - chip switches mid-stage: mid-typing, mid-swap to Quote, mid-Scheduled and mid-Done;
  - stepper clicks forward and back;
  - fast input: clicks 70 ms apart, arrow keys 60 ms apart, the same step five times, and chips 90 ms apart;
  - Replay, plus Pause and Play mid-run;
  - the hero scrolled out and back, once mid-typing and once mid-swap;
  - first load, with Manrope held 700 ms and the clip 1,100 ms.
- **Files.** Times are milliseconds on that run's page clock (`performance.now()`).
  - `diag/o/<w>/<run>/`: `clip.mp4`, `probe.json`, `perf.json`, `frames/`.
  - `diag/o/findings.json`: every finding, with its grab under `diag/o/grabs/`.
  - `diag/o/strips/`: filmstrips of the main glitches.
  - Round P's are the same under `diag/p/`.
  - The tools are `lib/runs.py`, `lib/demorec.py` and `lib/analyze.py`.

## The glitches (round O) and their status (round P)

| # | Glitch | Measured in round O (time, grab) | Round P |
|---|---|---|---|
| G1 | **Double-exposed text at every stage change.** O2's swap cross-dissolves the outgoing and incoming stages over each other. | Both stages stay readable (≥ 0.12 opacity) for a median of 83 ms (64–89 ms). At the worst frame, both are at ≥ 0.37. 270 instances across all runs. Examples: chat and quote @6651, quote and Scheduled @10335, Scheduled and Done @12982 (1440 autoplay). See `strips/S01-chat-quote-1440.png`, `S16`, `S12` and `grabs/048…054`. | **Fixed.** Out, then in. 0 instances in every run, fast input included (`motion/pair-01`, `pair-11`, `pair-12`). |
| G2 | **The action button shows both labels at once.** "Choose this quote" and "Quote chosen" cross-dissolve in one place, as do "Confirm complete" and "Task completed". | 22 instances, 34–76 ms, peak 0.41. @8721 and @15378 (1440 autoplay). See `S02-chosen-label-1440.png` and `grabs/055, 056`. | **Fixed.** The old label leaves (fast, 4 px up), then the new one comes in (base, from the hand-off). 0 instances (`pair-02`). |
| G3 | **The chosen fill pops.** The mark-gradient fill is a background-image swap, so it lands in one frame. Under it, `background-color` and `border-*-color` transition for 200 ms (paint properties). | Catalog: `T:background-color@q-btn`, `T:border-*-color@q-btn`. The gradient appears on the frame `is-chosen` lands (`S02`). | **Fixed.** The fill is a layer under the rim that fades (opacity, base). The button's own fill and edge never change. |
| G4 | **The thinking row pops out.** The orb row is removed in one frame and the reply takes its place, so the log reflows under it. | Every reply: 29 at 1440, 25 at 390. @1083 and @5107 (1440 autoplay). See `S03-thinking-pop-1440.png`. | **Fixed.** The row fades out (fast) where it is. The reply then rises 4 px in (base), and the log makes room by FLIP. 0 instances (`pair-03`). |
| G5 | **The composer grows and shrinks mid-typing.** When the scripted answer wraps, the composer goes from 44 to 66 px and the chat area above it jumps 22 px. It jumps back on send. | 48 instances. Layout shift 0.0005 at 1440 and 0.0025 at 390. @2935 and @3542 (1440). See `S04` and `S05`. | **Fixed.** The scripted answer types on one line that scrolls as it types; the composer never changes height. 0 composer resizes; 0 layout shifts inside the card (`pair-04`). The visitor's own typing still grows it as before. |
| G6 | **A chip wipes the chat in one frame.** The log is cleared and the new job's first message appears at full opacity. The rest of the card cross-dissolves at the same time. | @3569 (1440 chips-mid), on every chip and Replay. See `S09-chip-clear-1440.png`. | **Fixed.** The chat fades out. The new job is written in only once it has gone, and its first message rises in (`pair-09`). |
| G7 | **The business row's second line swaps in one frame.** Its tags and the proof line flip by CSS on the stage change, even while the row is still on screen fading. | Replay from Done @1426, chip mid-Done @40699, fast input @3529 (1440). See `S07-tags-proof-1440.png`. | **Fixed.** Between Quote, Scheduled and Done the line goes out, then in. When the whole row leaves, the line it shows is held until the row has gone. 0 pops (`pair-07`). |
| G8 | **The stepper jumps.** On every change the old step loses the mark colours and the new one takes them on the same frame. Nothing travels between them. | 102 changes, all on one frame. @6586 (1440 autoplay). See `S06-stepper-1440.png`. | **Fixed (P1).** One indicator travels between steps on a transform: Motion's spring at bounce 0, slow. The labels cross-fade (opacity), and passed steps keep a quiet violet bar. 0 jumps (`pair-05`, `pair-06`). |
| G9 | **The status line duplicates the stepper.** O2 already made them agree on every frame. | 0 disagreeing frames. | **Removed (P1).** The status line is gone and the head is the stepper alone, in a calm cap (see "What else changed"). |
| G10 | **Stages overlap under fast input.** Each stage change starts its own swap (a MutationObserver per `data-state` change), so the swaps stack. | Arrow keys 60 ms apart move 3–4 stage layers at once (390 rapid @2793–3003, `S08`). A chip during Done animates the chat, Scheduled and Done together (@40502). 30 instances. | **Fixed.** One controller and one transition. A new step meets each element where it is:<br>• content on its way in carries on;<br>• content on its way out keeps going;<br>• content held back never shows;<br>• a stage still coming in and under half shown is cut.<br>A step within 280 ms of the last cuts whatever is still moving and brings its rows in together. 0 instances; never two readable stages (`pair-08`, `motion/clip-fast-input-*`). |
| G11 | **Timers that overlap after a chip switch.** | None found. Round O's run number already drops every wait, and no run changed stage from an old run within 3 s of any chip. | **Still none.** The run number is kept, and transitions now have their own generation, so a pending hand-off is dropped too. |
| G12 | **The video swap.** (a) On phones the clip on screen jumps 29 px the instant a chip is pressed: the frame's `data-clip` changes its framing before the crossfade. (b) Chips 90 ms apart stack three clips, and one of them is never played (a frozen layer). (c) The fade starts on `loadeddata`, not when the new clip plays. | (a) 390 chips-mid @3575→3583, a measured 29 px vertical shift (`S10`). (b) 1440 rapid @7151 and @7685, 390 rapid @5833 (`S11`, `grabs/248, 249, 668`). | **Fixed.** Each video carries its own framing, so the clip on screen never moves. The new clip fades in (slow) only once it plays and has a frame on screen. One crossfade at a time: a clip still loading is dropped, and the latest pick wins. 0 stacked, 0 frozen, 0 jumps (`pair-10`). |
| G13 | **Inconsistent durations and easing.** There was one curve, but 14 timings. | Press 120 ms, the "Quote reviewed" tag 280 ms, messages and labels 200 ms, clip and photo 320 ms, the photo's scale 480 ms (over the 400 ms ceiling). O2's swap springs with 400 and 600 ms tails. The check pops on a bounce-0.15 spring (447–450 ms, overshoot; `S13`). The browser's smooth scroll uses its own curve. 320 ms visibility delays. | **Fixed.** One system from 02-Tokens/Motion.md: fast 120, base 200, slow 320, the one curve, and a 35 ms stagger. The indicator's spring has bounce 0. Every animation round P ran is in the catalog (`diag/p/findings.json` → `catalog`). Its declared durations are 120, 200 and 320 ms, plus:<br>• the indicator's spring (600 ms tail, 320 visually);<br>• the 10 s hold that keeps an arriving layer at 0 until its rows start (only while content is rewritten at the hand-off).<br>Shorter label fades (81–199 ms) appear only under fast input: Chrome shortens a CSS transition that reverses mid-way. |
| G14 | **Non-composited animation.** There was no width, height or top animation in the card: round O turned the grid-template-rows transitions off. | The chat scrolled by smooth `scrollTo` (round O's `toLatest`, `behavior: 'smooth'`): a main-thread scroll on the browser's curve, measured at 64–75 ms runs of scrollTop in `diag/o-cat`. The button's border and background colours and the check's background and box-shadow transitioned (paint). | **Fixed.** Inside the card only opacity and transform move. The chat moves by FLIP (a transform). Colour changes are layers cross-faded in place: step labels, the button fill and edge, the check. 0 layout-property animations in the catalog. |
| G15 | **Long frames during animations.** A step click rebuilt the whole card (log, quote, appointment, proof) in the handler. | With the screencast on: handlers of 23–71 ms of script, frames of 52–95 ms on fast clicks (1440 rapid). With the probe and the screencast off, over two passes: 7 frames of 50 ms or more in the demo runs (51–71 ms), 7 ms of script at most. | **Improved.** A step renders only what it shows, and only once it is off screen. With the probe and the screencast off, over two passes: 4 frames of 50 ms or more (50–80 ms), none with any script time. Data: `diag/perf-o1`, `perf-o2`, `perf-p1`, `perf-p2`, summarised by `lib/perfsum.py`. What remains is raster on this software-rendered box. |
| G16 | **Reflow beside the card.** "Pause the demo", "Play the demo" and "Replay the demo" change the control's width, and the note beside it re-wraps from two lines to one. | 1440 replay @4041 (paragraph 35→18 px tall; `S14`). | **Not fixed: outside the card** (the brief allows polish inside the card only). Proposed one-line fix, pixel-identical at rest: give the control `min-width` at the width of "Replay the demo". |
| G17 | **First load.** The script starts while Manrope is still loading. Manrope arrives at about 760 ms and re-sets the page's text. | Hero copy shift 0.0003 @801 (1440 firstload; `S15`). | **Partly fixed.** Round P starts the script once the fonts are ready (at most 1.2 s), so the first thinking row no longer lands during the swap. The swap itself (`font-display: swap`) is page-wide, outside the card. |
| G18 | **The Done photo arrives late.** It fades in 320 ms and scales from 1.04 over 480 ms, 260 ms after its stage, as a second beat. A jump to Done showed the empty well first. | @13241 (1440 autoplay; `S12`). | **Fixed.** The photo is one of the stage's rows (base). It is drawn only once decoded, so a late file fades in rather than pops. |
| G19 | **"Appointment set" lands with a snap and an overshoot.** The gradient snaps in while the tick pops on a bounce-0.15 spring. | @10738–11244 (1440). | **Fixed.** The fill fades (opacity, base) and the tick scales from 0.6 (base, no overshoot). |
| G20 | **The body never sits empty, but text overlaps instead.** O2's crossfade never left the body empty: under 0.5 opacity for one frame (about 20 ms). | 0 frames with nothing showing; the cost is G1. | **Out, then in, with no double exposure, and the body empty for at most a frame or so.** The incoming rows start when the outgoing ones are at a tenth (64 ms into fast, worked out from the curve for whatever opacity they leave from).<br>• **Autoplay.** The body dips under half for a median of 97 ms (1440) and 91 ms (390). It shows nothing at all for a median of 16 and 17 ms, 18 and 20 ms at most: one frame.<br>• **Stepper clicks, Replay, scrolling.** At most 60 ms (1440) and 35 ms (390).<br>• **Throughout.** The request row, the business row and the stepper stay on screen.<br>• **Fast input** (a step or chip within 280 ms of the last). What is still moving is cut, and the next stage's rows come in together at once, so each step shows at once and two stages never show together. Through the bursts of clicks, keys and chips the body is empty for at most 122 ms (1440) and 133 ms (390). |
| G21 | **Scroll out and back.** | The clock pauses below 35% visible and resumes where it was. A swap under way finishes off screen. Nothing glitched on return. | **Same, kept.** Transitions finish in real time (they are under 400 ms); the script's clock pauses. |
| G22 | **The send press pops.** `.send.is-pressed` scales to 0.94 with no transition. | Every scripted send. | **Fixed.** Transform, fast. |
| G23 | **Content changes under a fade.** On a stepper jump the whole card is rebuilt (`renderFinal`), so the stage still fading out can show the new content. | Every step click (it compounds G1). | **Fixed.** Content is rewritten only where nothing of it shows, or at the hand-off once what showed it has gone. |

## How the enterprise clips move, and how round O differed
Both clips were captured frame by frame at 3.3 fps, so the comparison is about choreography. Their timing in the clips isn't real: `05-References/Landing-References.md` → Motion.

**`motion-stripe-checkout-ui`**
- One product object holds still: the device frame, the browser chrome and the layout grid never move.
- The content inside changes in place, from the German checkout at €26.89 to the Japanese one at ¥5,000.
- The change happens between two captured frames (under about 300 ms), so no in-between frame shows both. The phone and the web checkout change on the same beat.
- Then it holds while the visitor reads, and changes one detail at a time.

**`motion-linear-nav-menu`**
- The menu panel and the page behind it stay perfectly still while the pointer moves.
- The only motion is a quiet hover state on the item under the pointer. Nothing slides in from elsewhere.

**Round O against them**
- **Duration.** The whole card body cross-dissolved for about 200 ms at every step, with two stages readable at once for 64–89 ms; Stripe never shows two at once.
- **Shape.** Labels cross-dissolved in one place. Rows popped. The composer and the chat jumped. The step changed colour in place, where Linear's single highlight is one quiet thing.
- **Durations.** They ran from 120 to 600 ms with springs that overshot. Stripe's changes read as one short move each.

**Round P takes their choreography**
- What stays is perfectly still: the stepper's track, the request row and the business row.
- What changes changes in one short move: out in 120 ms, then the rows in over about 270 ms, 35 ms apart.
- One thing travels: the indicator. Every beat uses the same three durations and one curve.

## What else changed in the card (besides the motion)
- **P1, the head.** The status line is gone, and the stepper is the card's cap: the dashboard texture's cap over body, with a hairline and the 1 px top highlight. The stepper sits centred in the cap with even air above and below.
  - The cap is 65 px against round O's 76 (61 against 74 on phones). The 11–13 px gained goes to the body.
  - Targets stay 44 px, with `aria-current`, the keyboard behaviour and the 2 px focus ring.
- **Passed steps** keep a quiet violet bar (50%) where round O's was solid. The current step keeps the mark's colours.
- **Chat rhythm.** Every reply has the same beats: the thinking row 450 ms after the message, reading for 1,100 ms, the reply, then 1,000 ms (1,400 ms before the quote). Typing is a steady 26 ms per character.
  - Round O's reply delays ran from 160 to 1,600 ms, set by the reply's length.
  - The orb stays in the thinking row only.
- **No new strings.** The status words (Draft, Quoted, Chosen, Scheduled, Done) leave the page with the status line.
