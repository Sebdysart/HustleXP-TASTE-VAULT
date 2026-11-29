---
tags: [hustlexp, design, references, motion]
---
# Motion (the library)

The animation library from motion.dev, added to the vault 2026-11-24 (Sebastian). The timing rules live in [[Motion]]; this note covers the tool. Status: vendored, not used on the landing page yet.

## What it is
Free and open source (MIT), formerly Framer Motion. One package for React, vanilla JS and Vue. The product repo already uses it (v13, per [[Motion]] → Tools). The vault copy is **14.14.0** (npm, 2026-11-24): check the changelog before moving prototype code into the repo.

`assets/vendor/motion/` holds:
- `motion.js`: the vanilla UMD bundle, global `Motion`, 191 KB (64 KB gzipped)
- `motion.dev.js`: the same build unminified, for debugging only
- `LICENSE.md`

The npm ESM entry only re-exports `framer-motion/dom`, so it isn't a standalone file.

## Loading it in a prototype
Inline it with no CDN, the way `build.py` inlines the CSS and demo: put `<script>/*MOTION*/</script>` before the demo script, replace `/*MOTION*/` at build time with `/home/claude/vault-new/assets/vendor/motion/motion.js`, then write `const { animate, inView, stagger } = Motion;`.

## What fits this page
- **`animate`** for state changes: a bubble appears, the quote slides in, "Quote reviewed" lands. It takes a tween or a spring. A spring keeps its velocity when interrupted, so use one where a hover or replay can cut an animation short.
- **`inView(el, fn, { amount: 0.4 })`** starts How it works when it scrolls into view, in place of the hand-written observer. If `fn` returns nothing, it fires once. If it returns a function, `fn` fires again on every re-entry.
- **`stagger(0.05)`** spaces chat or quote rows 40 to 60 ms apart (3 or 4 items).
- **`scroll`** only as a last resort. Scroll-linked effects and reveal-on-scroll are out ([[Motion]] → Remove).
- **React layout animation** (`layout`, `AnimatePresence`) for the product, not this page: the request card filling in, the quote card opening.

## Mapping to our scale
[[Motion]] sets the scale. [[North Star Mode]] allows one scripted intake sequence, with product-state changes at 200 to 320 ms. Animate only `opacity` and `transform`.

| Token | Tween | Spring |
|---|---|---|
| fast | `duration: 0.12` | `bounce: 0, visualDuration: 0.12` |
| base | `duration: 0.2` | `bounce: 0, visualDuration: 0.2` |
| slow | `duration: 0.32` | `bounce: 0, visualDuration: 0.32` |

Every tween takes `ease: [0.2, 0, 0, 1]` (our one curve), and every spring takes `type: "spring"`. Springs need `bounce: 0`, because [[Motion]] bans overshoot and Motion's default bounce of 0.25 overshot 2.8% in a test. Measured on 14.14.0, a slow spring reaches 95% at 290 ms but its invisible tail runs to about 540 ms, so use the tween where the 400 ms ceiling is strict.

## Reduced motion
Vanilla `animate` ignores the setting: under emulated reduced motion in Chrome, transforms still ran their full length. Check `matchMedia('(prefers-reduced-motion: reduce)')` and the `?poster` / `?final` flags first. If either applies, render the final frame without calling `animate`. In React, `<MotionConfig reducedMotion="user">` makes movement instant but still runs fades, so scripted sequences must hold their final state themselves.

## Reference clips
In `05-References/landing/`. They were captured frame by frame, so take what moves from them, not the timing ([[Landing References]] → Motion).
- `motion-stripe-faq-open.mp4`: the answer opens in place (React `layout`)
- `motion-figma-media-band.mp4`: content swaps in place (opacity, base)
- `motion-doordash-address-focus.mp4`, `motion-uber-pickup-focus.mp4`: a list drops under the input (opacity and a 4 px rise, base)
- `motion-linear-nav-menu.mp4`, `motion-moov-nav-menu.mp4`: a menu under the nav item (base)
- `motion-stripe-checkout-ui.mp4`: a card changes one detail at a time (slow, staggered)

Related: [[Motion]] · [[North Star Mode]] · [[Landing References]]
