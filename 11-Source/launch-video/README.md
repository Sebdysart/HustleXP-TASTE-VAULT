# Launch video source

Everything renders deterministically (virtual clock), so a scene can be re-rendered frame-identical.

- `film2.html` + `film2.js`: the v2 film; `renderAt(t)` draws any moment. Served by `lib.py` routes (`/lv/` = this folder's working copy, `/` = the vault root).
- `render_film2.py NAME START END`: renders a segment (2x supersampled, 16-sample motion blur in whip windows, fine grain) to `scenes/NAME.mp4`. Join segments with the concat demuxer (`-c copy`), add `music2.wav` with `-c:v copy`.
- `apprec.py intake|proposal OUTDIR`: records the real `hustlexp-mobile` web export frame by frame. Needs: `npx expo export --platform web --dev` with placeholder `EXPO_PUBLIC_*` values (API https://api.example.invalid, Firebase placeholders), and a local-only in-browser shim for `expo-secure-store` on web (`node_modules/expo-secure-store/build/ExpoSecureStore.web.js`; original kept here as `ExpoSecureStore.web.js.orig`). Never committed to the mobile repo. `appfake.py` answers Firebase and the API locally; `fixtures.py` holds the illustrative data.
- `music2.py OUT.wav`: synthesized music and sound design, cued to the v2 cuts.
- `keyframes2.py T1,T2,…`: quick stills for checks.
- Older: `film.html`/`film.js`/`render_film.py`/`music.py`/`demo_cap.py` (v1), `proof_cap.py`/`proof_stage.js` (test shot).
