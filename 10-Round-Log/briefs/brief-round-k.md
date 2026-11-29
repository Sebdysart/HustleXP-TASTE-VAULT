# HustleXP landing: round K (last code polish pass)

A second blind judge scored round J at 7.11 against a 7.36 reference average (up from 6.33 for round I). It now ties Uber and Thumbtack and beats DoorDash, TaskRabbit and Angi. FAQ, business band and footer match or beat every reference. Two sections still give it away: How it works and the media band. Read `/home/claude/north-star/judge-j/verdict.md` (all 10 fixes with sizes), the per-image reasons in `scores.tsv`, and the HX captures in `judge-j/capture/`.

**Execute all 10 of the judge's fixes.** Overrides (rules and founder decisions win):
- No gradients, glows, glass or sparkles; no Nextdoor logo or green; no invented numbers; the AI demo stays in the hero; no orb in the chat header; no visible video pause buttons; Nextdoor quotes verbatim with the "…" cuts.
- How it works: round J already used two surfaces; the judge still reads them as flat single grey. Make the difference unmistakable (measure L* separation, aim for 10+ between step card and UI card, as Uber's card on black) and give the UI card the page's one elevation shadow.
- Phone hero: photo capped about 280px, card overlapping only its bottom 64px, as the judge says.
- Desktop hero: 1px line instead of the 4px violet frame is the judge's call; try both by eye at 1440 against the Uber/Airtasker refs and keep the one that reads more premium. Chip row must not wrap unevenly (one row at 1440, or a deliberate 2×2).

## Start from
Round J: `/home/claude/vault-new/09-Prototypes/north-star-v2/j/`, source `/home/claude/north-star/work-full-j/`. Copy to `work-full-k/`, build to `north-star-v2/k/`. Rules `/home/claude/north-star/rules-ns.md`; deck `/home/claude/vault-new/04-Surfaces/Landing-Copy-Deck.md`. Load the `anthropic-skills:frontend-design` skill.

## Check and deliver
Re-capture with `/home/claude/north-star/judge-j/scripts/capture.py` (from the vault root; copy it into `work-full-k/judge/` if it writes elsewhere) and lay out each section as round J | round K | the judge's top reference in `work-full-k/side/`. Hygiene at 390/768/1024/1280/1440 as before (scanner 0, rendered contrast 0 fails, 44px, focus, reduced motion, no h-scroll, overlap 0, console clean, weight). Deliver the same file set in `k/`. Report concisely: per fix done/changed/skipped, weakest section.

Hard rules: no git, no publishing, no spending; write only in `work-full-k/` and `north-star-v2/k/`.
