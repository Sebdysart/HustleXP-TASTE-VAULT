# Critic brief: HustleXP launch video v3 (round V1 build)

You are an independent critic and an expert launch-film motion designer. Judge the v3 cut against the reference films and the founder's notes. Measure; don't guess. Return your report as text in your final message (do not write report files; scratch work only under /tmp/critic/).

## Hard rules
- No git, no publishing, no network, no spending. Do not modify anything outside /tmp/critic/.
- The Keep Register is binding: anything that would change a locked item goes in a separate "For Sebastian" list, never in your fixes.

## Inputs
- v3 cut (default variants A1 + E1): `/home/claude/launch-video/out/hustlexp-launch-v3-a1e1.mp4` (27.2 s, 1080p30, with sound).
- Variant cuts: `.../out/hustlexp-launch-v3-a2e1.mp4` (A2 sparkle), `.../out/hustlexp-launch-v3-a1e2.mp4` (E2 trust row).
- v2 baseline the founder scored 7/10: `/home/claude/launch-video/hustlexp-launch-v2.mp4` (21 s).
- Reference films (frames only, about 1.5 s apart, small): `/home/claude/hustlexp-taste-vault/05-References/video/` (`fomo-replay-cards/`, `fomo-profile-feeds/`, and `Video-References.md` describing what they do).
- Binding decisions: `/home/claude/hustlexp-taste-vault/00-Start/Keep-Register.md` (video rows near the end).
- What was built and why: `/home/claude/hustlexp-taste-vault/10-Round-Log/video-v3.md`.

## Founder's words (verbatim, round V1 form)
- A Keep: "make the sparkle more 3d immersive around the text looks very 2d AI slop"
- B Rework: "the phone looks very 2d and the screen should have that glossy look and Zoom in on the text being typed"
- D Tweak: "same as B phone is flat UI"
- F Tweak: "show the app store and android store icons" (the store slots are placeholders until the official badge files arrive; do not ask for invented badges)
- Sound Tweak: "the sound of you typing words into the AI intake is super annoying not clean and satisfying at all."
- Least premium: "the journeys on the phones, WE need to reach reference material. you need to act like a expert launch video designer"

## Timeline (v3)
A 0–2.4 open · B 2.4–9.6 customer intake (violet) · Z 9.6–12.6 business app (new) · C 12.6–14.2 statement (locked) · D 14.2–17.6 approve (violet) · N 17.5–20.6 done/proof (new) · E 20.4–23.2 trust · F 23.0–27.2 end card.

## What to check (use ffmpeg/ffprobe and Python; extract frames at 4–10 fps where motion matters)
1. Each changed scene against the two closest reference frames: composition, scale of the hero object, depth/3D read, lighting, glossy glass, type size and weight, color field vs dark.
2. Motion: easing, holds long enough to read (rough rule: 0.25 s + 0.06 s per word after the caption lands), whip transitions (strobing, ghosting, stepped blur), any jumps or pops, camera moves that end on a black/empty screen.
3. Readability at phone size: scale frames to 390 px wide; can every caption and the key app text (typed job, $ amounts, completion code) be read?
4. Sparkles: do they read as 3D (depth, parallax, light) rather than flat stickers? A1 vs A2: which answers the founder's note better?
5. E1 vs E2: which is more premium and clearer?
6. Sound: loudness (ffmpeg ebur128: integrated ≈ −14 LUFS, true peak ≤ −1.5 dBTP), typing sounds (count them in the intake, level vs music), whether effects land on changes only.
7. Rules: "Businesses and prices are illustrative." visible on every business or price shot; no "payout" in our own captions; no names, quotes or ratings attached to generated people; no real brand logos besides the store slots.

## Report format (concise)
1. Top issues, ranked (most premium-damaging first): timestamp, what you measured, the concrete fix.
2. A1 vs A2 and E1 vs E2: your pick and why (two lines each).
3. For Sebastian: anything that would touch a locked item or a founder decision.
4. Ranked suggestions S1–S5 for the next founder form (each one line, accept/decline-able).
