# HustleXP landing: round K.1 (regression fix + founder answers + tooling)

Small round. Founder feedback on round K: "the footer got messed up again", and "yes, gutter cleaning is a service we offer".

## 1. Footer: restore the blended footer (founder decision, locked)
In round F the founder said: "the footer shouldn't be separated like that, it should fade/blend into the page". Round G/H built that (full-bleed night scene, masked so the sky fades out of the page canvas above and the links sit on the lake fading into canvas below, no box). Round I's critic boxed it into a framed 1344 card with a border and radius; that broke a founder decision. Restore the round H footer treatment (source: `/home/claude/north-star/work-full-h/` src.html/style.css; render: `/home/claude/vault-new/09-Prototypes/north-star-v2/h/full-1440.webp` bottom). Keep round K's footer content (full area line, the added links). No frame, no border, no radius, no visible edge where the scene starts or ends; the CTA headline and input sit in the sky as in H. Check at 390 too (H's phone footer).

## 2. Gutter cleaning in the service list
Add "Gutter cleaning" wherever the services are listed: the services grid (there is no 3D character for it: put it in the "More services" set, or if the grid layout reads better, give it the hero gutter clip's poster as its image), the Services menu, the footer if services appear there, and the copy deck's service list (`/home/claude/vault-new/04-Surfaces/Landing-Copy-Deck.md`, append a dated decision line: "2026-11-24: gutter cleaning is a live service (founder)"). Also append: "2026-11-24: founder confirmed the Nextdoor reviewers (Julie F., Dennis W.) have no connection to the team."

## 3. Vendor Motion (motion.dev) into the vault
Founder asked to add https://motion.dev/ to the vault. In a scratch dir run `npm install motion`, then copy the vanilla ESM/UMD bundle(s) and LICENSE into `/home/claude/vault-new/assets/vendor/motion/`. Write `/home/claude/vault-new/05-References/Motion.md` (under 600 words): what Motion is (free, open source, formerly Framer Motion; React, vanilla JS, Vue), which APIs fit this page (`animate` with springs, `inView`, `scroll`, `stagger`, layout animation in React for the product), how to load it in a self-contained prototype (inline the vendored bundle, no CDN), how it maps onto the motion scale in `/home/claude/north-star/rules-ns.md`, reduced-motion handling, and pointers to the 7 local motion clips in `05-References/landing/motion-*.mp4`. Do not wire Motion into the page in this round.

## 4. Regression guard tool
Write `/home/claude/north-star/tools/regress.py`: captures every top-level section (by its id/landmark) of a given build at 1440 and 390 with Playwright (Chrome /usr/bin/google-chrome, served from `/home/claude/vault-new/` so `../../../assets` resolves, `?poster` to freeze motion), saves `baseline/<round>/<section>-<w>.png`, and in compare mode diffs a new build against a baseline per section (percent of changed pixels after a small tolerance, plus a side-by-side PNG for any section over 0.5%). Usage: `regress.py capture <round> <index.html>` and `regress.py compare <baseline-round> <index.html>`. Capture the baseline for your K.1 build as round `k1`.

## Start from / deliver
Round K: `/home/claude/vault-new/09-Prototypes/north-star-v2/k/`, source `/home/claude/north-star/work-full-k/`. Copy to `work-full-k1/`, build to `north-star-v2/k1/`. Run `regress.py compare` of K.1 against a capture of K: only the footer, services, and menu should differ; anything else changed is a bug, fix it. Hygiene at 390/768/1024/1280/1440 as before. Deliver the same file set in `k1/`. Report concisely.

Hard rules: no git, no publishing, no spending; write only in `work-full-k1/`, `north-star-v2/k1/`, `/home/claude/north-star/tools/`, `/home/claude/vault-new/assets/vendor/motion/`, `/home/claude/vault-new/05-References/Motion.md` and the copy deck lines named above.
