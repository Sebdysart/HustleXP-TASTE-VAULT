# Round P critique: demo motion

My own recordings: 11 runs at each width, 199 stage changes, CDP screencast plus my own rAF probe. Frames are in `shots/NN-*`, clips in `clips/`, and numbers in `measurements.json`.

## Verdicts
| Area | Verdict | Measured | Fix |
|---|---|---|---|
| Swap from rest (stepper, keys, Replay, autoplay) | **Good** | 0 double exposures in 199 changes; new stage in by 192–225 ms; body empty ≤50 ms; height holds at 516/528 | — |
| Chip switch | **Fix** | Body fully blank: median 69 ms, max 163 at 1440 (18–79 with no recorder); max 68 at 390 (`01`) | Write the new job into a hidden second log at the click. Start its rows with WAAPI `delay: 64ms`, not a setTimeout. Defer the clip's `load()` to +260 ms. Target ≤17 ms |
| Fast clicks (<300 ms) | **Fix** | The leaving stage is cut in one frame, then the lower card sits empty for up to 175 ms (1440) / 102 ms (390) (`02`) | Under 300 ms, swap in one frame: new rows at opacity 1 on the frame the old ones go |
| Indicator | **Fix** | Label lit at 99–140 ms, rows in by ~200. The bar is at 95% at 285–313 ms and creeps until 434–560, past the 400 ms ceiling (`03`) | Spring `visualDuration` 0.2, bounce 0: 95% at ~190 ms, settled by 350 |
| Typing | **Fix** | A steady 26 ms/char (38 chars/s). The one line scrolls sideways, up to 202 px at 390, and slices letters: "ies,", "n," (`05`) | 34 ms/char, +100 ms after a comma or period. A fixed 66 px (2-line) composer during the script, so answers wrap |
| Chat rhythm | **Good** | Thinking +438–450 ms, reply +1215–1244, read 991–1011, every job | — |
| Easing | **Good** | One curve; 120/200/320 ms; 6/8 px; 35 ms stagger; no overshoot | — |
| Clip crossfade | **Fix** | No flash, jump or stacking, but it lands as a second beat: 180–760 ms after the chip, behind the card (`06`). Chips ~300 ms apart play TV, then Cleaning, then land on Gutters ~900 ms after the last pick | Warm the clip on pointerenter/focus/touchstart. Fade it (320 ms) from the hand-off at 64 ms, on its poster until it plays. A newer pick drops the queue |
| Note (G16) | **Fix** (outside the card) | "Play the demo" re-wraps the note from 2 lines to 1 at 1440 (`07`) | `.ex-ctl { min-width: 99px }`, identical at rest |
| Reduced motion, scrolling, Replay | **Good** | 0 in-between frames; the clock pauses off screen and resumes cleanly | — |
| Regressions | **Good** | Text identical in 32/32 job × stage pairs; 0 px differ outside the card; labels 7.6–10.1:1 (O: 8.2–10.8); the cap fits at 360; 0 console errors | — |

**Nit:** the composer placeholder swaps in one frame. Fade it over 200 ms.
**Revert:** nothing.

## Against the references
- **Stripe** (`08`) changes device and web together, between two frames. P keeps a still frame and changes content in place, as Stripe does, but it misses the single beat:
  - the indicator lands 150–250 ms after the content;
  - the clip lands 200–450 ms after it;
  - chips and fast clicks show empty frames.
- **Linear**'s highlight stops crisply; P's bar creeps.

## Suggestions for the next form (ranked)
1. **One-beat pass:** the chip, fast-click, indicator and clip fixes. *[Motion only, inside the locked demo]*
2. **Typing that reads as typed.** *[The scripted composer; no new strings]*
3. **The note's min-width.** *[One CSS line outside the card, in the locked hero; identical at rest]*
4. **A real-phone take before scoring** (mid-range Android and iPhone, 4G). *[Founder's phones]* This box renders in software from local files; over 4G the clip (0.26–1.1 MB) lags more.

No declined item is re-pitched.
