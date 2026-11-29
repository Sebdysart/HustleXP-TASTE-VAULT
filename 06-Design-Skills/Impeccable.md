---
tags: [hustlexp, design, skills]
---
# Impeccable

https://github.com/pbakaus/impeccable. **Status: trial candidate, not run yet.** Not bundled here; install from GitHub when the trial runs.

## What it is (from its README, checked 2026-11-20)
- A design skill with 24 commands (for example `audit`) and a 62-rule detector.
- `npx impeccable detect <dir or URL>`. On a URL it checks the rendered page, including contrast and tiny text. That is the gap our scanner leaves.
- A Chrome extension, agent hooks, and `init` / `document`, which write a `PRODUCT.md` and a `DESIGN.md`.

## Why only a trial
- It overlaps avoid-ai-design on code checks. Running both on the same files breaks the one-scanner rule ([[Design Skills]]).
- `init` and `document` write a `DESIGN.md`. Never let it overwrite ours; run it outside the repo or skip those commands.
- Telemetry is on by default. Turn it off first: `npx impeccable telemetry off`.
- Live mode can run the CLI with the sandbox disabled. Don't use live mode.

## Trial plan
1. Render one area with the screenshot harness (`tools/shots/`, local, sample data), for example Home and /get-help on `localhost:5199`.
2. Run only `npx impeccable detect http://localhost:5199/…` and `audit` on that area.
3. Compare with the avoid-ai-design findings for the same files. Keep Impeccable only for what avoid-ai-design misses (rendered contrast, tiny text), and record the decision in [[Design Skills]].

Related: [[avoid-ai-design]]
