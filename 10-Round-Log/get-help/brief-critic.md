# Critic brief: /get-help revamp, round gh-1

You are an independent design critic. You did not build this page. Your job is to find what keeps it below reference quality and to write concrete, measurable fixes. Return your report as the final message text. Don't write report files. Don't edit any file under /home/claude/gethelp/gh-1 or the vault.

## What to review
- **Build:** `/home/claude/gethelp/gh-1/out/index.html`, opened with `?poster` so the compare switch is hidden. Source is in `src.html`, `gh.css` and `gh.js` in the same folder. The page includes the landing stylesheet; the page's own rules are in `gh.css`.
- **Live page today** (the "before"): `/tmp/gh/desk-full.png` and `/tmp/gh/phone-full.png`, plus `/tmp/gh/cat-full.png` (the service step after tapping Yard work).
- **The house bar:** the landing prototype the founder scored 9/10, `file:///home/claude/hustlexp-taste-vault/09-Prototypes/north-star-v2/p/index.html?poster`. The get-help page must read as the same product as this.
- **References the founder approved** (capture them yourself with Playwright, at 1440 and 390 where possible):
  - https://v0.app: the composer as hero, with chips.
  - https://getsupport.apple.com: product tiles for choosing a category.
  - https://www.thumbtack.com: homepage search plus how it works.
  - Airbnb's amenities picker: multi-select tiles with a lit selected state. Use https://www.airbnb.com filters or any public Airbnb screen you can reach; if none is reachable, say so.

## Binding rules (Keep Register; these beat any critique)
Read `/home/claude/hustlexp-taste-vault/00-Start/Keep-Register.md`, especially the "/get-help revamp" table at the end. Also read `01-Principles/AI-Slop-Tells.md` and `Taste-Principles.md`. The key locks:
- Canvas #07060B. Violet #7B1AFB. Lavender #B69CFF for active and selected states.
- Geist for display, Manrope for UI.
- No glows, glass blur, sparkles or decorative gradient fills. Dashboard tonal shading is allowed.
- No shine or sweep on buttons. Motion level is medium.
- The footer blends into the page and is never boxed.
- The 3D characters stay.
- The headline "What can we help you with?" stays (founder).
- Locked copy: the trust titles, the Step 2 line, "HustleXP platform fee", the first-job offer, and the service-area line.
- No invented numbers, ratings or reviews.
- Lean page: no new sections.

If a fix would touch a lock, put it under "For the founder" instead of the fix list.

## What to do
1. Drive the page at 1440×900 and 390×844 (dpr 2):
   - hero;
   - typing in the composer, focus;
   - an example chip;
   - Add photos (use any small PNG);
   - a service tile → the picker → select two → Continue → the composer with the attached tag;
   - Escape;
   - the FAQ;
   - the footer.
   Also check 768 and 1024.
2. Compare each section with its reference and with the landing bar. Measure, don't guess: type sizes, weights, line lengths, spacing rhythm, contrast on rendered pixels, alignment, tap targets (44px), focus visibility, motion timings.
3. Return:
   - **Top 10 fixes**, ranked by impact. Each one names the section, the problem, the evidence (a measurement or what you saw), and the exact change (property and value, or the markup change).
   - **For the founder:** anything that would touch a lock, or a judgment call.
   - **Ranked suggestions** for the founder's next review form: 3 to 5 ideas, each one line, each something he can accept or decline.
   - **Bugs:** console errors, overflow, focus traps, broken states.

Keep it under 900 words. Be blunt. The founder wants "the highest quality output yet".
