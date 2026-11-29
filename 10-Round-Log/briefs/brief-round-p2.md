# Round P fix pass: the demo moves as one beat

Read `/home/claude/north-star/critique-p/review.md`, then its shots and clips, before you start.

**Where to build:** in place, from `/home/claude/north-star/work-full-p/` to `/home/claude/vault-new/09-Prototypes/north-star-v2/p/`. First keep a copy as `north-star-v2/p-pre/`, and rebuild `work-full-p/prod/`.

**Scope:** inside the hero demo card only, plus the clip swap the card drives. The Keep Register binds.

## Fixes
1. **Chip switch: no blank card.**
   - At the click, write the new job into a hidden second chat log.
   - Start its rows with a 64ms animation delay set at the click, not a timer that a busy page can stretch.
   - The outgoing body stays visible until the incoming body starts. Aim for an empty body of 50ms or less at the median, and 80ms or less worst case, measured with the recorder off.
2. **Fast clicks (under 300ms apart): swap in one frame.** No fade-out, and the lower card is never empty.
3. **Stepper indicator.** Spring duration 0.2s at bounce 0, so it reaches 95% at about 190ms and settles by 350ms or less. It should land on the same beat as the content, not after it.
4. **Typing reads as typed.**
   - 34ms per character, with +100ms after commas and periods.
   - Use a fixed 66px two-line composer, so answers wrap instead of scrolling sideways. No letters sliced at any width from 360 to 1440.
   - The card height must not change. Take the space from inside the card if you need it.
5. **The clip lands on the same beat as the card.**
   - Warm the target clip on chip hover, focus or touchstart (`preload` / `load()`).
   - Fade from the 64ms hand-off, showing the poster until the video is actually playing.
   - A newer pick drops anything queued, so fast chips settle on the last pick within about 300ms. Defer the heavy load of a not-warmed clip as the critic suggests.
6. **Composer placeholder:** fade it over 200ms instead of a one-frame swap.

Do **not** change the note or Replay control outside the card (G16). That needs the founder's OK and is on his form.

## Check and deliver
- **Re-record with the critic's scripts** (`critique-p/scripts/`), and also measure with the recorder off. Show before/after numbers for each fix in `work-full-p/p2/report.md`, with clips in `work-full-p/p2/clips/`.
- **Regression:** `regress.py compare p` must show 0 px outside the card. Before must equal round O.
- **Hygiene** at 6 widths: contrast at every stage and job, reduced motion, focus, console, and weight.
- **Capture:** `regress.py capture p2`. The prod build must match.
- **Clean up** the 1.6GB raw frames in `critique-p/runs/` only after you've reused what you need; delete them at the end.

**Hard rules:** no git, no publishing, no spending. Write only in `work-full-p/`, `north-star-v2/p/`, `north-star-v2/p-pre/`, `tools/baseline/p2/`, the compare output folder, and (deletions only) `critique-p/runs/`.
