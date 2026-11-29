# Research for round L: live site, dashboard textures, type specimen

The founder rated round K 6.5/10. His three biggest notes:
- **Typography:** "our typography screams Airtasker, not the high-tech enterprise trust that other sites have like Mercury and Apple."
- **Texture:** the business section, How it works and services need the texture polish of "our current business dashboards". He asks: "have you found any of the textures (NOT colors) from the dashboard components? They're good."
- **Nav and buttons:** the nav should be kept as it is on https://www.hustlexp.app/ ("very minimalistic"). He likes the "Sign in" and "Continue with" buttons on https://www.hustlexp.app/sign-in.

You research and make comparison boards. You do not edit the landing page.

## A. Live site capture
The live site is reachable from the shell. Use Playwright with Chrome at /usr/bin/google-chrome.
- Capture https://www.hustlexp.app/ (nav and first screen) and https://www.hustlexp.app/sign-in at 1440 and 390.
- Record the computed styles of:
  - the nav: height, logo size, link type, spacing, the CTA, any border or background, and its scroll behavior;
  - every button on sign-in: background (and whether it's a gradient), border, box-shadow including inset highlights, radius, height, type, icon treatment, and hover and focus states.
- Save the images and a `live.md` with exact values.

## B. Dashboard textures (not colors)
- The product repo is at `/home/claude/hustlexpsitefinal`, which has a fresh `origin/main`. Read it with `git show origin/main:<path>`, or a `git worktree add /tmp/hx-main origin/main`. Do not touch its branches or commit.
- Find the business-dashboard and Provider OS surfaces and list how they make texture and depth:
  - card chrome, hairline and inner borders, top-edge highlights, inset shadows;
  - noise or grain, dot or grid patterns, layered surfaces, dividers, data typography such as tabular numbers and mono.
- Product screenshots are in `/home/claude/vault-new/05-References/product-states/` (ps-business-*). Look at them too.
- Write `textures.md`: each technique with its CSS (copied from the source, with file:line) and where it is used.
- Flag any technique that conflicts with our landing rules (`/home/claude/north-star/rules-ns.md`: no gradients, glows or glass). The founder may unlock these, so list them; don't drop them.

## C. Type specimen
- Build `specimen.html`, rendered to `specimen-1440.png` (plus 390), on our canvas #07060B with violet #7B1AFB. Each candidate shows:
  - the locked headline "Your to-do list, handled." at hero size;
  - a 64px section heading ("What can we help you with?");
  - the quote price "$193.50";
  - one Manrope body paragraph under it.
- Candidates, all free and open-licensed (get them from npm `@fontsource/*` or `@fontsource-variable/*`; no CDN):
  1. Archivo Condensed 800, the current one (control).
  2. Manrope 600–700 with tight tracking. It's the product's own display font: `tailwind.config.ts`, hero is 800 at −0.04em.
  3. Geist 500–600.
  4. Inter Display or Inter Tight, 600, tight.
  5. One more high-tech grotesk of your choice: Instrument Sans, Host Grotesk or Schibsted Grotesk.
- Tune the weight and tracking of each to its best, by eye, against Mercury (`05-References/landing/ref-*-mercury-*`) and Apple (`ref-media-apple-*`). Put a crop of each reference at the top of the board.
- Show the HustleXP logo (`/home/claude/vault-new/09-Prototypes/north-star-v2/k1/mark.png`) beside each candidate, so the match with the mark can be judged.

## D. Texture board
- Using the techniques from B and the sign-in buttons from A, build `texture-board.html` and `.png`.
- Show the same three objects, a business request card, a How it works step card and a services tile, in three treatments:
  1. today's round K.1 style;
  2. dashboard texture applied;
  3. dashboard texture plus the sign-in button style.
- Same colors throughout; only texture changes.

## Deliver
- Put everything in `/home/claude/north-star/research-l/`.
- Report concisely: the key nav and button values, the top texture techniques, and your ranking of the type candidates for "high-tech enterprise trust, matches the mark", with one line of reasons each.
- No git writes, no publishing, no spending.
