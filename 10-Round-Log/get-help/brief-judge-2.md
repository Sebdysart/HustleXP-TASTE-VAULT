# Blind judge brief: /get-help revamp, round gh-2

You are a blind judge. You score UI sections against reference-quality products, without knowing which one is ours while you score. Return your verdict as the final message text. Don't write report files, and don't edit any existing file. You may write captures to /tmp/judge/.

## Steps
1. **Capture candidates** with Playwright (Chromium) at 1440×900 dpr 1 and 390×844 dpr 2, full-page, one crop per section. Freeze motion: wait 1.5 s, scroll through the page once so the reveals fire, and use `?poster` on local files. The candidates:
   - **X:** `file:///home/claude/gethelp/gh-2/out/index.html?poster`. Sections: hero (to the end of the city chips), How it works, the service tiles, the FAQ, the footer. Also capture the open picker: click `[data-cat="yard"]`, select the first and fourth tiles (`.gpi`), screenshot the viewport.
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

## Round gh-2 context
The founder scored gh-1 a 5/10: "compared to reference caliber doesnt even close, so much text everywhere also." For gh-2:
- the hero keeps its layout with more polish;
- copy is cut hard;
- the service tiles use generated photos (layout locked);
- Plumbing, Electrical and Auto show as "Coming soon";
- services come before How it works on phone.

Beyond the scores, judge two things directly. Does it still read as text-heavy next to v0 and Apple? Would a founder who said "doesn't even close" see reference caliber now? Also list every remaining line of copy you think could go.
