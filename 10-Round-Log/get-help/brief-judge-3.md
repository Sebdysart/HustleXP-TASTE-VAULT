# Blind judge brief: /get-help revamp, round gh-3

You are a blind judge. You score UI sections against reference-quality products, without knowing which one is ours while you score. Return your verdict as the final message text. Don't write report files, and don't edit any existing file. You may write captures to /tmp/judge/.

## Steps
1. **Capture candidates** with Playwright (Chromium) at 1440×900 dpr 1 and 390×844 dpr 2, full-page, one crop per section. Freeze motion: wait 1.5 s, scroll through the page once so the reveals fire, and use `?poster` on local files. The candidates:
   - **X:** `file:///home/claude/gethelp/gh-3/out/index.html?poster`. Sections: hero (to the end of the city chips), How it works, the service tiles, the FAQ, the footer. Also capture the open picker: click `[data-cat="yard"]`, select the first and fourth tiles (`.gpi`), screenshot the viewport.
   - **Y:** the live page today, as screenshots: `/tmp/gh/desk-full.png`, `/tmp/gh/phone-full.png` and `/tmp/gh/cat-full.png` (its picker). Crop the matching sections.
   - **References:**
     - https://v0.app (hero composer);
     - https://getsupport.apple.com (category tiles);
     - https://www.thumbtack.com (hero, how it works);
     - https://www.airbnb.com (any multi-select or filter UI you can reach; skip it if it's unreachable).
     - The house bar: `file:///home/claude/hustlexp-taste-vault/09-Prototypes/north-star-v2/p/index.html?poster` (hero, services, FAQ, footer).
2. **Pool the crops by section type** (composer hero, how it works, category tiles, picker, FAQ/footer). Copy each to a random ID name (for example `a7f3.png`) and write the key to `/tmp/judge/key.json`. Don't read the key until every crop has a score.
3. **Score each crop 1–10** on enterprise polish, clarity, hierarchy, craft (spacing, type, alignment) and how fast the action reads. Give each score one sentence of reason. Score phone and desktop separately.
4. **Open the key.** For each section, report:
   - X's score;
   - Y's score;
   - the reference average;
   - the gap X minus the reference average.

   Then give the overall gap at desktop and at phone.
5. **List the 5 changes** that would close X's largest gaps. Each one is concrete: the section, what to change, and roughly by how much.

Scores swing about ±0.5 between runs, so lean on the gaps. Keep the report under 700 words.

## Round gh-3 context
The founder scored gh-2 a 6/10: "like the direction... but doesn't look as welcoming and friendly as this light mode". His light reference is `/tmp/ref/site/index.html`; render it too and treat it as a reference for warmth. He wants to stay in dark mode, made as friendly as that light page. gh-3 adds:
- a violet faceted hero with a white composer;
- heavier display type;
- framed job photos beside the composer;
- solid violet step numbers on a tinted band;
- warmer tile photos;
- one-line captions;
- no trust row.

The compare switch also has Hero: Violet / Dark. Capture `?poster` (violet) and `?poster&hero=dark` as two separate candidates.

Judge directly: is gh-3 as welcoming and friendly as his light reference while staying dark? Which hero variant is stronger, and why?
