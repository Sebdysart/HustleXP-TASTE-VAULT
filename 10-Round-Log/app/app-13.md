# App-13: progressive disclosure pass (2026-12-10)

**Founder:** shared a "Progressive disclosure" reconnaissance prompt: "use this to enhance the current flow".

The full audit is in the Project doc `claude/app-progressive-disclosure-audit.md`: inventory, layer audit, ranked friction, before/after table, implementation and validation.

**Summary:**
- **Proposal:**
  - The name appears once, with a one-line trust summary that expands to all facts.
  - "The job" (work, window) moves under the amount.
  - The price breakdown stays fully visible.
  - The action bar moves below the price.
- **Request:** the latest update plus a one-line explainer. Earlier updates are behind a disclosure, and the full request is behind a thumbnail summary card. Share moves to More.
- **Task:** the latest update with the breathing dot, then "All N" to expand the timeline. "Job details" is a summary that keeps the $ paid visible.
- **More (…):** now a sheet listing each screen's actions. It used to do nothing.
- **Component:** one accessible disclosure with `aria-expanded`, `inert` while closed, keyboard support, and an animated height with blur-in content.
- **Switch:** Progressive disclosure on (App-13) / off (App-12).

**Rules kept:** no costs, fees or consequential actions hidden; nothing removed.

**Fix:** focus could scroll the phone frame, so the frame now uses `overflow: clip`.
