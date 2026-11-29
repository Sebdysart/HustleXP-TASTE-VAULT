# Round K.1 system: round K, the blended footer restored, gutter cleaning added

Source: `/home/claude/north-star/work-full-k1/` (`src.html`, `style.css`, `demo.js`, `build.py`; checks `contrast.py`, `tgt.py`, `collide.py`, `a11y.py`, `weight.py`). Everything not listed here is round K's (`../k/system.md`).

## Footer (founder decision, round F: "it should fade/blend into the page")
- Round H's treatment is back. Round I's framed card (1344 card, border, radius, `--inset` ground) is gone. The night scene runs full width, and a mask on the image fades it in from the page canvas at the top and out into the canvas under the lake. There's no frame, border or radius, and no edge where the scene starts or ends (measured: at most 1 grey level row to row at both edges, 390 to 1440).
- The closing head and input sit in the sky; the links sit on the lake's reflection. Desktop: scene `clamp(560, 42.6vw, 720)`, CTA 140 down, links 132 up into the scene, footer padding 40. Phones and tablets (below 960): scene 520, CTA 96, links 96 up. Below 600 the scene is 600 and the links 112 up, because K's 40 px head takes two lines (H's 32 took one) and the input has to stay clear of the treeline as in H.
- Round K's content stays: the full area line, "Describe your task" under Product, "How it works" under Businesses, and Company as one list on phones.

## Gutter cleaning (founder: a live service)
- Services grid: no 3D character exists for it, so it joins "More services" after Yard cleanup. A photo tile would be the odd card out in a grid of characters. 1200+: the tile's chips run four over three. 960-1199: the label, then four over three in columns (seven chips would otherwise wrap five and two). Phones: one more chip in the scrolling row.
- Services menu: "More services" in four columns, four over three, with no label wrapping.
- Footer: it doesn't list services, so nothing changes there.
- Deck: "gutter cleaning" was added to the Services items, with the dated decision line.

## Regression guard
`/home/claude/north-star/tools/regress.py capture|compare`. Baselines are `tools/baseline/k` (round K) and `tools/baseline/k1` (this build), at 1440, 1280, 1024, 768 and 390. K.1 against K: only the footer, services and menu differ.

## New strings
- "Gutter cleaning" (services grid chip and Services menu link, `/get-help?service=gutter-cleaning`). It is in the deck's Services items as of 2026-11-24.
