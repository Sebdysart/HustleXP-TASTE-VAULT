# Launch video source

Everything renders deterministically (virtual clock), so a scene can be re-rendered frame-identical.

## v3 (round V1 build, 2026-12-02)
- `film3.html` + `film3.js`: the v3 film. Three.js (0.170, `npm i three` in the working folder) draws the phones, lifted cards, glints and trust tiles in two WebGL layers (behind and in front of the type). `?a=1|2` picks the sparkle variant, `?e=1|2` the trust variant. A and C reuse the v2 code and timing (C +3.0 s).
- `phone3d.js`: the 3D phone (extruded body, glass, self-lit screen under a clearcoat, sheen, buttons, studio environment). `p3test.html` + `p3shot.py`: still tests.
- `apprec.py SCENE OUTDIR` with `DPR=4`: scenes `intake`, `proposal`, `bizhome`, `bizquote` (business export: `HUSTLEXP_APP_VARIANT=business`, `APP_ROOT=…`, `FIXTURES=fixtures_biz`), `done` (`FIXTURES=fixtures_done`). `appflow.py` explores flows step by step.
- `render_film3.py NAME START END [query]`: needs Chromium with `--use-angle=swiftshader`. 2x frames, 1x for the 16-sample motion-blur frames. Keep at most two renders at once (memory).
- `music3.py OUT.wav [1|2]` (E variant), `assemble3.py` (joins segments, two-pass loudnorm to -14 LUFS / -1.5 dBTP, preview copies, strip frames), `regress3.py` (A and C against v2, pixel compare), `judgepool.py` (blind pool), `f3shot.py` (stills), `critic-brief-v3.md`, `judge-brief.md`.

## v2

- `film2.html` + `film2.js`: the v2 film; `renderAt(t)` draws any moment. Served by `lib.py` routes (`/lv/` = this folder's working copy, `/` = the vault root).
- `render_film2.py NAME START END`: renders a segment (2x supersampled, 16-sample motion blur in whip windows, fine grain) to `scenes/NAME.mp4`. Join segments with the concat demuxer (`-c copy`), add `music2.wav` with `-c:v copy`.
- `apprec.py intake|proposal OUTDIR`: records the real `hustlexp-mobile` web export frame by frame. Needs: `npx expo export --platform web --dev` with placeholder `EXPO_PUBLIC_*` values (API https://api.example.invalid, Firebase placeholders), and a local-only in-browser shim for `expo-secure-store` on web (`node_modules/expo-secure-store/build/ExpoSecureStore.web.js`; original kept here as `ExpoSecureStore.web.js.orig`). Never committed to the mobile repo. `appfake.py` answers Firebase and the API locally; `fixtures.py` holds the illustrative data.
- `music2.py OUT.wav`: synthesized music and sound design, cued to the v2 cuts.
- `keyframes2.py T1,T2,…`: quick stills for checks.
- Older: `film.html`/`film.js`/`render_film.py`/`music.py`/`demo_cap.py` (v1), `proof_cap.py`/`proof_stage.js` (test shot).
