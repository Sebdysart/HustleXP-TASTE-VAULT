# Critique for round P: demo motion polish

**Where things are**
- Round P: `/home/claude/vault-new/09-Prototypes/north-star-v2/p/index.html`
- Round O, for comparison: `?compare=before`
- Serve from `/home/claude/vault-new/` with Playwright and Chrome (`/usr/bin/google-chrome`).

**Write only in** `/home/claude/north-star/critique-p/`. No git, no publishing, no spending.

## Background
The founder gave round O 9/10. He said: "the interactive DEMO is a little buggy, the animation doesn't quite execute seamlessly … polish enhancement upgrades to make it like enterprise grade UI."

Round P changed only the hero demo card:
- the stepper is now the status, and the status line is gone;
- stage changes go out, then in;
- one controller drives the demo;
- one timing system;
- the chat rhythm is consistent;
- clips crossfade on chip change.

## Builder's evidence
- `/home/claude/north-star/work-full-p/diagnosis.md`: 23 glitches, each with a status.
- `work-full-p/motion/`: before/after filmstrips and side-by-side MP4s.

## Your job
Independently verify that the demo now feels seamless and enterprise grade.
1. **Record your own runs**, at 1440 and 390:
   - autoplay for each job;
   - chip switches mid-stage;
   - stepper clicks, fast bursts, keyboard;
   - Replay;
   - scrolling away and back;
   - reduced motion.
2. **Look at the frames yourself.** Don't trust the builder's numbers.
3. **Compare** with `/home/claude/vault-new/05-References/landing/motion-stripe-checkout-ui.mp4` and `motion-linear-nav-menu.mp4`.

**Find anything that still reads as janky or cheap:**
- the brief empty gap during the out-then-in, up to about 120ms under fast clicks;
- the typing speed;
- easing;
- the stepper indicator;
- the clip crossfade;
- the note re-wrap the builder left outside the card (G16);
- anything new the rebuild introduced.

**Check for regressions:**
- stage content;
- contrast;
- the locked parts of the hero.

## Output
`review.md`, under 600 words, plus key frames or clips. It should contain:
- your verdict on each area: good, fix, or revert;
- concrete fixes, with ms and px values;
- up to 4 ranked suggestions for the founder's next form. Respect the Keep Register at `/home/claude/vault-new/00-Start/Keep-Register.md`, and don't re-pitch anything already declined.
