---
tags: [hustlexp, design, process]
---
# Round Protocol

How every design round runs from round L on. It exists for two reasons:
- **Good work stays good.** The footer regressed twice because a critic's note overrode a founder decision.
- **Sebastian and Claude stay on the same page.** Every round starts from his answers and ends with his score.

**Skill:** this protocol is packaged as the `ui-design-rounds` skill. Invoking it in any Claude session runs this loop against this vault. The skill holds the general workflow; this note and [[Keep Register]] hold the HustleXP specifics, and they win where the two differ.

## The loop
1. **Baseline.** Capture every section of the current build at 1440 and 390 (`tools/regress.py capture <round>`).
2. **Founder review.** Sebastian opens the preview and fills in the round questionnaire. For each section he gives a score, a verdict (Keep / Tweak / Rework) and a note. He also answers the global questions: overall score, least premium thing, assets, motion, open decisions. **The form always ends with Claude's own suggestions, each one accept or decline.** Unrated sections are locked as Keep only if he says so.
3. **What I heard.** Claude restates the answers as a short list: what locks, what changes, what's new. Sebastian corrects it in one line, or says go. Nothing is built from a misread.
4. **Keep Register update.** Sections and elements marked Keep, and every explicit decision, go into [[Keep Register]] as locked.
5. **Brief.** Every item names its source: [founder], [critic], [judge] or [rule]. The Keep Register is binding. Critic and judge suggestions that touch a locked item are dropped, and listed for Sebastian instead.
6. **Build.** A builder agent works from the brief. Before stopping, it compares each section it changed side by side with that section's references in `05-References/landing/` and `external/`.
7. **Critique loop, up to two passes.**
   - An independent critic compares each section with its references and writes measured fixes.
   - A blind judge scores our sections mixed into the reference pool.
   - The builder fixes what the two agree on.
8. **Before/after switch (adopted round M).** Every visible change of the round can be turned off in the preview (`?compare` shows a small Before/After switch), so Sebastian compares old and new before it is kept.
9. **Regression guard.** `regress.py compare` against the baseline. Any change to a locked section that the brief didn't ask for is reverted before publishing.
10. **Hygiene gates.** Scanner 0, rendered contrast 0 fails, 44px targets, visible focus, reduced motion, no horizontal scroll, overlap 0, clean console, page weight.
11. **Publish.** Publish the preview, with a before/after for each changed section and the next questionnaire. Back to step 2.

## Video rounds (launch video, from 2026-12-01)
The same loop, with scenes in place of sections. Started on Sebastian's ask: "can we use the same workflow we for refining/upgrading the UI on this launch video?"
- **Sections = scenes.** The launch film is cut into named scenes (v2: A open, B app intake, C statement, D quote, E trust, F end card, plus Sound). Each gets a Keep / Tweak / Rework verdict on the form.
- **Baseline.** Key frames per scene go to `09-Prototypes/launch-video/<version>/frames/`, plus a small preview file (under 3 MB) in the same folder. The full 1080p master stays out of the repo.
- **Before/After.** The preview page plays the previous version and the new one, with scene markers, so Sebastian compares cuts while watching.
- **References.** `05-References/video/` ([[Video References]]): the fomo films he set as the bar. The blind judge pools our scene frames with the reference frames, at the same size, under random IDs.
- **Regression guard.** The film is rendered from `11-Source/launch-video/` on a virtual clock, so every frame is reproducible. A locked scene must render frame-identical (0% changed) at its sampled timestamps; any change the brief didn't ask for is reverted.
- **Honest content in video.** Product UI comes from the real apps (the site and `hustlexp-mobile`) with illustrative sample data, never mockups. "Businesses and prices are illustrative." is on screen whenever a business or price shows. No captions or names on generated footage. No App Store or Play claims until the apps are live there. The first-job offer stays out until checkout waives the fee.
- **Sound** is its own row on the form (keep / tweak / replace with Sebastian's track / none). Claude can't listen to audio, so Sebastian's ear is the only check on it.

## Scores
- **Sebastian's score** (1–10) is the record. The target is 9.5.
- **The judge's number** is the gap to the reference average: Uber, Thumbtack and Airtasker for marketplaces; Stripe, Ramp, Mercury and Wise for fintech. The page passes the bar when the gap is 0 or better against both groups. Both scores are reported every round.

## Parallel tracks
- **Assets.** Claude writes a prompt for each slot. Sebastian generates it (Flow), or Claude generates it with Higgsfield only within a credit budget he has approved. Every asset passes the authenticity check before it's used:
  - no logos or text;
  - correct hands and tools;
  - varied light, no perfectly spotless surfaces;
  - the job reads at phone size;
  - clips loop cleanly or hold on their last frame.
- **Motion.** Motion ([[Motion Library]]) carries the springs, in-view and scroll work, mapped to the [[Motion]] scale. The seven local reference clips set the timing feel.
- **Copy.** Every new string goes into [[Landing Copy Deck]] as proposed until Sebastian approves it.

## Resources each round uses
- The board (`05-References/external`).
- The 87 section references and 7 motion clips (`05-References/landing`).
- The product states (`05-References/product-states`).
- Mobbin (real app flows and sections).
- [[North Star Mode]] rules, [[Brand from the Mark]] and [[Quality Scorecard]].
- The avoid-ai-design scanner.
- The product repo, for the real IntakeOrb, scenarios and tokens.
- Founder-generated clips.
- The Nextdoor proof.
