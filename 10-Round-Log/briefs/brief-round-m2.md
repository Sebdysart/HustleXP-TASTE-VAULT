# Round M fix pass (Round Protocol step 7)

A critic reviewed round M's own changes. Read `/home/claude/north-star/critique-m/review.md` and its `side-*.png` mock-ups.

**Build in place:** `/home/claude/north-star/work-full-m/` → `/home/claude/vault-new/09-Prototypes/north-star-v2/m/`. First keep a copy of the current `m/` as `m-pre/`. The Keep Register (`/home/claude/vault-new/00-Start/Keep-Register.md`) still binds.

Apply only these refinements to round M's own changes:

1. **"handled." gradient: the critic's Fix A.** Drop the bevel stop and soften each seam by 0.6%: `linear-gradient(116deg, #6a3aff 0%, #7242ff 37.7%, #9a37fb 38.3%, #a849fb 73.7%, #e4b2fa 74.3%, #efcbfc 100%)`. Re-check contrast on rendered pixels: at least 3:1 everywhere, at all 5 widths.
2. **"Quote chosen" weight.**
   - **Fill:** make it deeper, so it stops competing with the "Describe your task" button: `linear-gradient(115deg, #3a0fc0, #5a1ad8 58%, #6a22e6)`.
   - **"Payment comes next":** set it at 78% white, which must keep AA contrast.
   - **Scope:** the same treatment wherever S1 colors appear on "Quote chosen".
3. **Active step and stage bars:** end the gradient at #C673FB, not #E6B6FB.
4. **Services spacing.** Keep every figure whole at every width; re-run your figure checker from 360 to 1440.
   - Bring the third row back to 224px, with the drywall figure at 196px.
   - House cleaning: `--fig: 290px`.
   - Close the extra gap above the "More services" chips, back to about 43px.
5. **The Before/After switch (preview only).**
   - Below 1100px, show only the two buttons.
   - Give it a 1px dashed edge, so it reads as a preview tool rather than part of the nav.
   - Keep 16px or more from its neighbours.
   - Hide it under `?poster`, so regression baselines and judge captures leave it out.

Nothing else changes.

## Check and deliver
- **Before view:** with the switch on Before, round L must still match at 0%.
- **After view:** run `regress.py compare m <index.html>`. Only the items above may differ from round M. Then run `regress.py capture m2`. Captures use `?poster`, so the switch isn't in them.
- **Hygiene** at 390/768/1024/1280/1440: everything from round M, including rendered contrast on the gradient word and on "Quote chosen".
- **Side-by-sides:** M-pre | M2 for each item, in `work-full-m/side-m2/`.
- **Report:** keep it short.

**Hard rules:**
- No git, no publishing, no spending.
- Write only in `work-full-m/`, `north-star-v2/m/`, `north-star-v2/m-pre/`, `tools/baseline/m2/`, and the compare tool's output folder.
