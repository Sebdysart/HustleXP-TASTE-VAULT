# HustleXP landing: round P (demo polish to enterprise grade)

The founder gave round O **9/10** and locked the full hero demo as Keep. His words:
- "the interactive DEMO is a little buggy, the animation doesn't quite execute seamlessly. We should prob look for just polish enhancement upgrades to make it like enterprise grade UI."
- On the demo itself: "look for polishing enhancements on the demo."

He accepted **P1**: let the stepper be the status. Drop the "Request · …" status line above the stepper.

He also made Nextdoor Merged final. Retire B-refined: remove it from the source and the switch.

Before you start, read:
- `/home/claude/vault-new/00-Start/Keep-Register.md` (binding)
- `Round-Protocol.md`
- `/home/claude/north-star/critique-o/review.md`

**Where you work:**
- The source is round O's fix pass: `/home/claude/vault-new/09-Prototypes/north-star-v2/o/` and `/home/claude/north-star/work-full-o/`.
- Copy it to `work-full-p/` and build to `north-star-v2/p/`.
- Load `anthropic-skills:frontend-design`, and read `/home/claude/vault-new/05-References/Motion-Library.md` and `02-Tokens/Motion.md`.

## Scope
Only the hero demo card changes, plus the removal of B-refined. Everything else must stay pixel-identical to round O.

## 1. Diagnose first. Don't guess.
Record the demo the way a visitor sees it, at 1440 and 390, using Playwright video or a CDP screencast at 60fps if you can.
- **Runs to record:**
  - autoplay through all four stages, for each of the four jobs;
  - chip switches mid-stage;
  - stepper clicks forward and back;
  - fast repeated clicks;
  - "Replay";
  - scrolling the hero in and out of view mid-animation;
  - first load, including font and video loading;
  - the typing or arrival of chat messages.
- **Write `work-full-p/diagnosis.md`.** List every glitch you can see or measure, each with a timestamp and a frame grab:
  - double-exposed text while stages cross-fade;
  - elements that pop instead of easing;
  - layout shift inside the card or around it;
  - jumps in scroll or card height;
  - the stepper indicator jumping instead of sliding;
  - text reflowing mid-animation;
  - timers that overlap after a chip switch, so two stages animate at once;
  - the video swapping with a flash;
  - inconsistent easing or durations between parts;
  - dropped frames (long tasks over 50ms);
  - anything that animates `width`, `height` or `top` instead of `transform` and `opacity`.
- **Compare** with the enterprise motion clips in `05-References/landing/motion-*.mp4`, especially `motion-stripe-checkout-ui` and `motion-linear-nav-menu`. Describe how their timing and choreography differ from ours.

## 2. Fix to enterprise grade
- **P1: the stepper is the status.**
  - Remove the status line.
  - The stepper's active indicator moves between steps as one element, sliding on a transform with a spring at bounce 0, rather than each step switching its own color.
  - Completed steps show a quiet done state.
  - Keep `aria-current`, the keyboard behaviour, and 44px targets.
  - Use the space you gain to calm the card head.
- **Stage transitions: no double exposure, never blank.**
  - Use a choreographed out-then-in: outgoing content fades and moves about 4–8px within about 120–160ms, then incoming content fades and moves in with a short stagger of about 30–40ms per row, within about 220–280ms total.
  - Rows shared between stages stay put. Use FLIP or a Motion layout animation for anything that changes position.
  - The card's height never changes.
- **One timing and easing system** for the whole demo. Take the durations and the curve or spring from `02-Tokens/Motion.md`, and make every part use them: chat bubbles, quote rows, checks, the stepper, stage swaps and the video swap.
- **Chat arrival.** Messages arrive with a consistent rhythm. Any typing indicator is subtle and product-like, not gimmicky. The orb stays in the thinking row, never in the header.
- **One controller.** A single state machine drives the demo, with cancellable timers. A chip switch, a stepper click, Replay or leaving the viewport cancels everything in flight before the next thing starts, so nothing ever overlaps. Pause autoplay when the hero is off-screen and resume it cleanly on return.
- **Video swap on chip change.** No flash. Crossfade the two video layers, or hold the poster until the new clip can play.
- **Performance.** Animate only `transform` and `opacity`. No long tasks over 50ms during animations. Use `will-change` only while an animation runs.
- **Reduced motion.** Instant state changes, with everything still working.
- **Small polish the diagnosis surfaces.** Fix it, inside the card only.

## 3. Retire B-refined
Merged is final. Remove the B markup, CSS and JS, and the Nextdoor toggle from the switch. The switch keeps only Before/After, where Before is round O at Merged.

## Check and deliver
- Re-record the same runs after your fixes. Put before and after filmstrips and short MP4 clips of the demo, at 1440 and 390, in `work-full-p/motion/`. Show that every glitch in `diagnosis.md` is resolved; mark each one fixed, or explain why not.
- Regression with `regress.py compare o2`: only the hero card may differ, plus whatever the B removal changes. With Merged as the default, there should be no visible change outside the card.
- Before must equal round O at 0%.
- Hygiene at 5 widths: scanner, contrast at every stage and job, 44px, focus (stepper), reduced motion, overflow, collide, console, and weight.
- Capture with `regress.py capture p`. Rebuild the production build in `work-full-p/prod/` and check that it matches.
- Report concisely, listing any new strings.

**Hard rules:**
- No git, no publishing, no spending.
- Write only in `work-full-p/`, `north-star-v2/p/`, `tools/baseline/p/`, and the compare tool's output folder.
