# HustleXP landing: round L

Round K was rated **6.5/10** by the founder. This is the first round run under the Round Protocol (`/home/claude/vault-new/00-Start/Round-Protocol.md`).

Read these before touching anything:
- **Keep Register:** `/home/claude/vault-new/00-Start/Keep-Register.md`. It is binding; locked items beat this brief, critics and judges.
- **Founder review and picks:**
  - Typeface: **Geist**.
  - Texture: **3, dashboard texture plus sign-in buttons**.
  - Gradients: **unlocked** for the dashboard card shading and the sign-in button finish.
  - Nav button: **"Describe your task"**.

Every item below is tagged with where it came from.

## Research to build from
`/home/claude/north-star/research-l/` contains:
- `live.md` and `live/`: exact live nav and sign-in button values.
- `textures.md` and `dash/`: dashboard techniques with CSS and file:line.
- `fonts/`: Geist and the other OFL fonts.
- `specimen.html`: the Geist settings.
- `texture-board.html`: treatment 3, which is the target look.

## Items
1. **Type [founder].**
   - **Display:** Geist replaces Archivo everywhere display type is used: hero, section heads, prices and big numerals. Start from the specimen settings (headline 560, −0.04em; heading −0.035em; price −0.02em) and tune by eye at every width.
   - **Body and UI:** Manrope stays.
   - **Numerals:** tabular figures in prices and data rows.
   - **Licence:** inline the woff2 subset you need and keep its OFL file. Remove Archivo.
   - **Aim:** the page should read Mercury/Apple, not Airtasker. Weights stay at 500–600; no 800 display.
2. **Nav [founder].** Rebuild it to match the live hustlexp.app nav exactly (`live.md` §1).
   - **Bar:** 72px, with a 1px bottom hairline.
   - **Brand:** 44px mark and the Manrope 800 20px wordmark.
   - **Links:** Get help, For businesses, Demo, About, Blog, pointing to the live site's routes. Then "Sign in" as a text link.
   - **Button:** one 40px button with 8px radius, reading **"Describe your task"**. It is transparent and translucent over the hero. Once the headline passes under the bar, the bar fades to near-black in 280ms with the violet-to-clear 1px edge, and the button turns violet.
   - **Phone:** 36px mark, a 44px menu toggle, and the live open panel.
   - **Remove:** the Services dropdown.
   - **Focus:** keep our visible 2px #B69CFF ring.
3. **Texture [founder: treatment 3].** Apply the dashboard techniques from `textures.md` to the hero demo card, trust, services tiles, How it works and the business section:
   - cap and body split by a hairline;
   - hairline ruled rows;
   - edged inner wells;
   - the tight under-shadow (which replaces the halo `--lift`);
   - the tonal diagonal surface (unlocked);
   - flat clipped facets on violet buttons and the corner facet;
   - 36px icon wells;
   - edge-plus-fill pills;
   - the 2px stage bar;
   - tabular numerals.

   **Buttons:**
   - **Secondary and dark buttons** get the sign-in smoked material: rim, insets, lip, tight drop and hover sweep. Leave out `backdrop-filter`, because glass blur is still banned.
   - **The primary violet button** keeps its color, with the dashboard's inset highlight and flat facet.
   - **Keep the focus ring visible:** the live sign-in focus ring is too faint for our rule.

   **Colors don't change.** FAQ and footer are locked; do not restyle them.
4. **Hero videos loop [founder].** Every hero clip (gutters, TV, faucet, cleaning) plays continuously and never stops on its last frame. Remove the play-once-hold logic.
   - Re-encode each clip with a short crossfade (about 0.4–0.6s) built into the loop point, so the end flows into the start.
   - Pick the crossfade window where the motion is most similar.
   - Same warm grade. MP4 + WebM + poster.
5. **Nextdoor, made enterprise [founder: "gimmicky, not clean, doesn't emphasize enterprise"].** Drop everything that imitates Nextdoor's posts: post cards, tags, avatars, business rows and the giant "29".
   - **Model:** Mercury's or Stripe's customer-quote treatment. Look in `05-References/landing/` (Mercury, Wise, Stripe, Ramp) and in Mobbin if useful.
   - **The quote:** one large quote from Julie in Geist at about 36–44px, choosing her strongest verbatim sentence or sentences (with "…" cuts only).
   - **Attribution:** "Julie F., Union Hill" plus "Recommended on Nextdoor".
   - **Second tier:** a smaller row with Dennis's two lines, dated.
   - **Proof line:** "29 recommendations on Nextdoor".
   - **Texture:** quiet and generous, in the new texture system.
   - **Unchanged:** quotes stay verbatim, there's no Nextdoor logo or green, and the `NEXTDOOR_URL` constant stays.
6. **People band becomes a montage [founder].** One continuous montage, about 2s per shot, with hard cuts on motion. Shots:
   - the founder's new raking clip: `/home/claude/vault-new/assets/montage/rake-leaves-v1.mp4` (1920×1080, 6s, has audio, so strip it);
   - the gutter clip: `assets/montage/gutters-v1.mp4`;
   - pressure wash and paint (the people-band sources);
   - from `/home/claude/vault-new/assets/footer-montage/`: drill (blurred, as approved), arrive, walk-up, mover, van, fence talk.

   **Order:** start with the raking clip. Use a rhythm of wide, close, wide. Drop any shot that fails the authenticity check: logos or text, warped hands, a brand-red battery.

   **Format:**
   - 16:9 at desktop, 4:5 at phone, each a separate encode.
   - It loops seamlessly.
   - One warm grade across all shots.
   - Keep each encode around 2.5MB or less.
   - It loads lazily when the band nears the viewport.

   **Copy:**
   - The locked heading "Real jobs, done by local businesses." stays.
   - No captions that present the generated people as real customers or providers.
   - Remove the frame-plus-inset layout. The montage is one big, well-framed video, in the new texture system.
7. **Services [founder: keep/tweak].** Keep the layout and gutter cleaning. Polish type and texture to match the mark. The current character art stays until the founder's brighter re-renders arrive.
8. **How it works [founder: texture like the business dashboards].** Treatment 3. It should feel like product: cap and body, ruled rows, the stage bar and tabular numbers.
9. **Business [founder: tweak]** and **trust [founder: tweak].** Keep the layouts. Apply the texture, the sign-in buttons and the color polish. The founder's note on the business section: "layout good, needs polishing on the texturing and colors; the sign-in and continue-with buttons are good; should seem high tech".
10. **Motion [founder: medium, Uber/DoorDash].**
    - **Library:** wire in Motion from `/home/claude/vault-new/assets/vendor/motion/motion.js` (inline it; read `05-References/Motion-Library.md` and `02-Tokens/Motion.md`).
    - **What moves:** springy UI (chips, cards and buttons on press and hover, the demo card state change, the nav button), in-view reveals with stagger for section content, and a subtle scroll-linked move on the montage frame.
    - **Springs:** large or layout moves use `bounce: 0`. Small UI elements may use bounce up to 0.15, because the founder asked for springy; this overrides the no-overshoot line in the Motion note for small UI only.
    - **Reduced motion:** turns it all off and shows final states.

## Locked, not to change (the regression guard checks these)
FAQ and footer stay pixel-identical to round K.1, except for type changes caused by the font swap. Also locked:
- the headline text;
- every copy string except the new Nextdoor layout and nav labels;
- the AI demo in the hero;
- no orb in the chat header;
- no visible pause buttons;
- the keyboard-focus-only video control.

## Start from
- **Round K.1:** `/home/claude/vault-new/09-Prototypes/north-star-v2/k1/`, with source in `/home/claude/north-star/work-full-k1/`.
- **Your copies:** copy the source to `work-full-l/` and build to `north-star-v2/l/`.
- **Skill:** load `anthropic-skills:frontend-design`.

## Check and deliver
1. **Before stopping,** lay each section out side by side as K.1 | L | its best reference (`05-References/landing`, and `external` where the critic used it). Fix what still loses.
2. **Regression check:** `python3 /home/claude/north-star/tools/regress.py compare k1 <your index.html>`. FAQ and footer must change only by the type swap; describe any other diff in a locked section, or revert it.
3. **Hygiene** at 390/768/1024/1280/1440:
   - scanner 0 (annotate the unlocked gradients);
   - rendered contrast 0 fails;
   - 44px targets;
   - visible focus;
   - reduced motion;
   - no horizontal scroll;
   - overlap 0;
   - clean console;
   - page weight (first screen at or under 1.8MB, and report the whole page).
4. **Baseline:** capture with `regress.py capture l <index.html>`.
5. **Report concisely:** each item done, changed or skipped with the reason; new strings for the copy deck; the weakest section.

**Hard rules:** no git, no publishing, no spending. Write only in `work-full-l/`, `north-star-v2/l/` and `/home/claude/north-star/tools/baseline/l/`.
