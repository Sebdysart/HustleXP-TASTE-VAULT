# HustleXP landing: round M (small, founder-scoped)

Founder rated round L **7/10**. This round changes only what he asked for or accepted.

Before you start, read:
- **Keep Register:** `/home/claude/vault-new/00-Start/Keep-Register.md`. It is binding. As of round L, hero, nav, trust, Nextdoor, How it works, the montage, business, FAQ and footer are all locked.
- **Round Protocol:** `/home/claude/vault-new/00-Start/Round-Protocol.md`.

**Start from** the round L fix-pass build: `/home/claude/vault-new/09-Prototypes/north-star-v2/l/`, with source in `/home/claude/north-star/work-full-l/`. Copy the source to `work-full-m/` and build into `north-star-v2/m/`.

**The mark's colors**, sampled from `mark.png`:

| Facet | Color |
|---|---|
| Deep indigo | about #4A00F0 / #5000F0 |
| Violet | about #9030F0 |
| Pink-lavender highlight | about #E0B0F0 |

Sample them yourself and refine.

## Changes (each one is founder-requested and unlocks only the named item)
1. **Remove the shine.** Take out the shine/sweep/flicker animation on the dark smoked buttons, on hover, press and click [founder: "gimmicky shine flicker, take it out"]. Keep the button material, the 1px lift, and the springy press from Motion. Check every smoked button on the page.
2. **Show the service characters whole** [founder: "a lot of the characters got cut off"]. No heads, hands, props or feet clipped, at any width (390 to 1440). Resize, re-anchor, or let the tile height follow the figure. Keep the whole-tile links and the layout. This section is not locked.
3. **FAQ and footer headings at 52px** to match the rest of the page, scaling the same way as the other section heads [founder]. Change only their size: no other change to the FAQ or footer.
4. **Restyle the FAQ and footer buttons.** The footer "Describe your task" and the FAQ "Contact support" use the new button styles (primary: faceted violet; secondary: smoked, no shine). [The founder skipped this question; this is the stated default.]
5. **Color "handled." in the mark's gradient** [founder pick]. Use faceted stops from the bolt: indigo, then violet, then the lavender highlight, angled like the mark rather than a soft blend. Use `background-clip: text` with a solid fallback.
   - **Contrast:** every part of the word must hold at least 3:1 against #07060B, since it's large text. Lighten the indigo end if needed, and check on rendered pixels.
   - **Phone:** the word also takes the gradient at 390.
6. **S1: product wins in the mark's colors** [founder accepted].
   - **Where:** "Quote chosen", the "Quote reviewed" check, the active step, and the 2px stage bar.
   - **Scope:** the hero demo card and How it works.
   - **Look:** mark-colored, matching the bolt; a facet gradient is fine on fills and bars.
   - **Untouched:** everything else in those locked sections.
   - **Contrast:** text on the new fills meets AA.
7. **P1: before/after switch** [founder accepted].
   - **What it is:** a small, preview-only fixed pill, visible by default, reading "Round M · After / Before". "Before" turns off changes 1–6 at once and shows round L exactly.
   - **How:** scope round M's CSS under a class on `<html>`, so turning it off is one class toggle.
   - **Keyboard and screen readers:** reachable by keyboard, with `aria-pressed`.
   - **Placement:** it must not cover content at 390 (bottom-left, small).
   - **Production builds:** a build flag (`build.py --no-compare`) removes it, for the build Martin gets.

## Do not change
Everything else.
- **No critic ideas:** none this round. The founder declined the footer sky retune, the ramp primary buttons, the lavender details and the restraint rule.

## Check and deliver
- **Regression check:** run `python3 /home/claude/north-star/tools/regress.py compare l2 <index.html>` with the switch set to After.
  - Only these may differ: the hero headline word, the demo card's state colors, How it works' state colors and stage bar, the services section, the FAQ/footer heading size and buttons, and the button hover/press.
  - Anything else that differs gets reverted.
  - With the switch on Before, the page must match round L at 0% everywhere.
- **Hygiene** at 390/768/1024/1280/1440:
  - scanner 0 (annotate the gradient text and state colors as founder picks);
  - rendered contrast 0 fails (including the gradient word);
  - 44px targets;
  - visible focus, including the switch;
  - reduced motion;
  - no horizontal scroll;
  - overlap 0, with the switch counted;
  - clean console;
  - page weight.
- **Capture:** run `regress.py capture m <index.html>`, After state.
- **Side-by-side:** save round L | M for each changed section in `work-full-m/side/`.
- **Report:** keep it short. For each change, done/changed/skipped; plus any new strings.

Hard rules: no git, no publishing, no spending. Write only in `work-full-m/`, `north-star-v2/m/`, and `tools/baseline/m/` (and the compare tool's own output folder).
