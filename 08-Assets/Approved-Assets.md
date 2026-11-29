---
tags: [hustlexp, design, assets]
---
# Approved Assets

Every image in this vault that may be used, what it's for, and what still needs a fix. Rejected images were deleted on 2026-11-20; their verdicts are in the project docs. Code is adapted to these assets, never the other way round. UI is never shipped as an image.

## Rules for generated images
- Never name, quote or rate a generated person, or present one as a real provider, customer or staff member. Never pair one with a claim.
- Reject on sight: bad hands or faces, garbled text, any logo or brand mark (workwear patches such as Carhartt-style squares count), vehicle badges, readable licence plates.
- Faces are fine when natural; Sebastian approves any image where a face is clear.
- Real pilot-job photos (with permission) replace generated ones as they arrive.

## Ready to use
| Image | Use | Notes |
|---|---|---|
| ![[r4-B-hero-cleaner-v1.webp]] | Home hero rotation | Strongest of round 4: natural dark left side, believable light |
| ![[r4-B-hero-painter-v1.webp]] | Home hero rotation | Single work light, painter turned away |
| ![[r4-D-about-street-v3-fixed.webp]] | About, 21:9 | Dark firs on the left, porch lights, wet road. Cropped back to exact 21:9 |
| ![[r4-D-about-workbench-v2.webp]] | About, 21:9 | Lamp-lit pegboard, natural dark foliage on the left |
| ![[r4-C-business-owner-phone-v2.webp]] | For businesses, 3:4 | Face visible, screen not visible. Plaid shirt, no print |
| ![[r4-C-business-truck-v1-fixed.webp]] | For businesses | Plain pickup; plate lettering patched locally |
| ![[r4-A-bolt-front-v1.webp]] | 404, loading, empty states only | Right silhouette but glassier than the logo. Transparent PNG beside it. The logo file stays the brand mark |
| ![[r4-A-bolt-threequarter-v1.webp]] | Empty states, loading, turntable source | Same limit as the front view |
| ![[r4-A-bolt-facets-v1.webp]] | Texture or crop | Facet macro |
| ![[night-sky-eastside-v2-21x9.webp]] | Home night band (desktop), source for the sky loop | In the repo (`public/brand/generated/`) |
| ![[night-sky-eastside-v2-9x16.webp]] | Night band (mobile) | In the repo |
| ![[scene-driveway-handoff-v1-16x9.webp]] | Trust section, hero candidate | Clear natural faces, plain clothing. In the repo |
| ![[scene-sofa-movers-steps-v2-16x9.webp]] | Moving help | In the repo |
| ![[scene-tv-mounting-v2-16x9.webp]] | Mounting and installation | Check the tiny tool-bag patch at full size. In the repo |
| ![[scene-homeowner-phone-v1-3x4.webp]] | Quote and trust section | In the repo |
| ![[obj-lawn-care-mower-v3.webp]] | Lawn care card | Violet on one part. In the repo |
| ![[obj-yard-cleanup-rake-v2.webp]] | Yard cleanup card | In the repo |
| ![[style-anchor-cube-v1.webp]] | Reference #1 for every 3D object prompt | Never shipped |

Also here: the 10 live 3D trade characters (`assets/characters/`), the logo files (`assets/hustlexp-mark.png`, `-240.png`, `-crystal-720.webp`, `logo-bolt.svg`), the two current Home visuals (`assets/eastside-*.webp`, from `public/visuals/`) and Manrope (`assets/fonts/`).

## Needs a fix before use
| Image | Fix |
|---|---|
| ![[r4-B-hero-movers-v1.webp]] | Carhartt-style square label on the back pocket of the man on the left |
| ![[r4-B-hero-leaves-v1.webp]] | Carhartt-style chest patch; small garbled print under "YARD WASTE" |
| ![[r4-B-hero-tv-v2-fixed.webp]] | The local patch reads as a smudge on the drill; garbled text on the TV box. Needs a proper inpaint |
| ![[r4-C-business-driveway-v2.webp]] | Pocket patch on the jacket, mark on the wheelbarrow. Clear faces: Sebastian approves |
| ![[r4-C-business-driveway-alt-v1.webp]] | Carhartt-style chest patch. Clear faces: Sebastian approves |

Inpaint with Nano Banana Pro ("plain fabric, no print" / "plain metal, no text"). Higgsfield's in-image editor may cost credits, so check with Sebastian first.

## Waiting for review (in Sebastian's Downloads, not in the vault yet)
- Round 4 F: six empty-state objects.
- Round 4 H: the night-sky loop (from the 21:9 sky) and the bolt turntable (from the bolt front view).

## Footer: v1 rejected (Sebastian, 2026-11-22), being replaced
v1 "looks super AI". It's still in PR #33 and the prototype until the replacement lands; don't use it anywhere else. The replacement is a montage of short clips of different providers at different homes, with one shared overcast documentary look: a handyman arriving, a cleaner walking up, a mover greeted at the door, yard care, a painter, a homeowner's goodbye wave. Made in Google Flow (Nano Banana Pro frames, then a model test between Omni Flash 1.2 and Veo 3.1 Quality, all 6s, 720p, 16:9). Prompt: `claude/footer-montage-flow-prompt.md`. The Higgsfield version (`claude/footer-montage-chrome-agent-prompt.md`) is the fallback.

### Montage clips so far (Google Flow, 2026-11-22)
Clips 1 and 2 are 1280×720; clips 3, 5 and 6 are 1920×1080, all 16:9, 24fps, about 6s, with an audio track (strip it in the edit). They look far more real than v1: overcast light, worn clothes, a mossy roof, cracked concrete, wet leaves, and people absorbed in what they're doing. Generated people: never name, quote or rate them.

| Clip | Verdict | Use | Fix |
|---|---|---|---|
| ![[footer-m-clip-1-arrive-v1-still.webp]] `assets/footer-montage/footer-m-clip-1-arrive-v1.mp4` (4.8 MB): handyman at the pickup, Redmond craftsman | **Keep, with a fix** | 0–1.2s (at the tailgate, facing the truck) and 4.3–6.0s (walking away, back to camera) are clean | A Carhartt-style square patch on the jacket's chest pocket is visible from about 1.5s to 4s. Use only the clean ranges, or blur the patch. A small red-and-white tag on the toolbag reads as a tool handle; check it at footer size |
| ![[footer-m-clip-2-walkup-v1-still.webp]] `assets/footer-montage/footer-m-clip-2-walkup-v1.mp4` (7.8 MB): cleaner walking up to a Bellevue split-level | **Keep** | All 6s; the camera follows her gently up the path | No text or logos found on the vacuum or caddy. The green bottles in the caddy are unreadable at this size |
| ![[footer-m-clip-3-mover-v2-still.webp]] `assets/footer-montage/footer-m-clip-3-mover-v2.mp4` (4.9 MB, 1080p, 5.3s, trimmed by Sebastian): mover carrying a box through an open townhouse door, alone, seen from behind | **Keep** | 3.2–5.2s (used in the cut) | A house number ("…45") is in the top corner early in the clip, so the cut starts after it. A small square patch on the back trouser pocket is too small to read at footer size; blur it if it ever runs larger |
| ![[footer-m-clip-p-pressure-wash-v1-still.webp]] `assets/footer-montage/footer-m-clip-p-pressure-wash-v1-blurred.mp4` (1080p, 5.0s): woman pressure-washing a mossy driveway, light drizzle | **Keep (blurred)** | 0.5–2.8s in the cut. A clean stripe appears through the moss; real-looking spray and rain | The garbled house number ("1ELP") and the washer's red brand label are blurred with motion tracking, because the camera drifts. Already in the stored file; the original isn't kept |
| ![[footer-m-clip-c-fence-talk-v1-still.webp]] `assets/footer-montage/footer-m-clip-c-fence-talk-v1.mp4` (1080p, 5.0s): homeowner and handyman at a repaired fence, seen from behind | **Keep** | 0.5–3.0s in the cut: he gestures at the new boards, she looks and nods | Clearly different people, no mouths visible, plain jacket. He turns to profile near the end |
| ![[footer-m-clip-d-drill-v1-still.webp]] `assets/footer-montage/footer-m-clip-d-drill-v1-blurred.mp4` (1080p, 5.0s): handyman kneeling, drilling a shelf bracket in a lived-in living room | **Keep (label blurred), Sebastian's call** | 0.4–2.8s in the cut: drilling at the bracket. After about 3.5s he lowers the drill and the tracker loses the battery | The battery's red brand label is blurred and greyed with a CSRT tracker that follows it. The drill body stays green (generic at footer size). His face is in profile with a beard; it reads as real |
| ![[footer-m-clip-5-paint-v1-still.webp]] `assets/footer-montage/footer-m-clip-5-paint-v1.mp4` (2.9 MB, 1920×1080, 6.0s): painter rolling a wall in a lived-in living room | **Keep** | All 6s. Long, even roller strokes, a covered floral sofa, paint-flecked overalls, window light | No text or logos found. The roller reaches the top of the frame at about 1–2s, so the 3:1 desktop crop needs to sit higher (around 35%) or use the lower strokes (3–6s). The tape runs at mid-wall rather than at the skirting board; that reads fine |
| ![[footer-m-clip-6-van-v2-still.webp]] `assets/footer-montage/footer-m-clip-6-van-v2.mp4` (3.6 MB, 1080p, 4.0s, trimmed by Sebastian): handyman walking to a plain white van, alone, seen from behind | **Keep** | 1.4–3.9s (used in the cut) | No logos; red tool handles in the bag only |

### Montage cut v6: the current cut (2026-11-22, in PR #33)
![[footer-montage-v6.mp4]]

`assets/footer-montage/footer-montage-v6.mp4` (1.14 MB) / `.webm` (0.75 MB) / `-poster.webp`: 15.1s, 1470×490 (3:1), with no audio and hard cuts. The shots are colour-matched: each is pulled 60% toward the shared average balance, then saturation is set to 0.9.

| # | Shot | Source and range |
|---|---|---|
| 1 | Pressure washing | 0.5–3.6s |
| 2 | Painter | clip 5, 2.6–5.6s |
| 3 | Drilling a bracket | drill, 0.4–3.3s (the label blur holds to about 3.4s) |
| 4 | Mover | clip 3 v2, 2.6–5.2s |
| 5 | Fence conversation (the ending) | 0.4–3.8s |

**How we got here (cuts v1–v5, files removed):** v1 was mostly people walking. v2 and v3 had too few scenes and too many backs. v4 and v5 ended on an older homeowner stepping out to look at his driveway; Sebastian said it didn't fit the montage ("just an old dude walking out"). The lesson: a payoff shot needs the result and the provider in it. A customer looking at something off-screen reads as random. Ending on the customer-and-provider conversation works better.

Rejected (Sebastian, 2026-11-22: "AI slop"): v1 of clip 3 (the mover let in by the customer), clip 4 (the model cloned the raker into two identical men) and clip 6 (the porch wave and the provider walking off). The pattern: the three keepers each show **one person doing an ordinary task, unaware of the camera**. The rejects show two people interacting on cue (holding a door, waving goodbye), which reads as staged choreography, or a duplicated person. Replaced by single-person clips 3 v2 and 6 v2 (prompts: `claude/footer-montage-final-clip-prompts.md`). Yard work (clip 4) is still open.

Seedance 2.0 video v1 (it finished after the trial ended), 10s, 1470×630, 24fps, no audio track, start frame = footer still #2 (Nano Banana Pro, 21:9).

![[r4-footer-video-v1-loop.mp4]]

| File | What |
|---|---|
| `assets/round-4/footer/r4-footer-video-v1-loop.mp4` (1.13 MB) / `.webm` (1.25 MB) | v1 loop (rejected, placeholder in PR #33). 10s: the first 5s forward, then reversed, so it loops without a jump. In the repo as `public/brand/generated/footer/footer-scene-v1.*` (PR #33) |
| `assets/round-4/footer/r4-footer-video-v1-poster.webp` | Poster and reduced-motion still (frame 0, which is still #2) |
| `assets/round-4/footer/r4-footer-video-v1-source.mp4` (8.9 MB) | The original 10s, for re-editing only |

Review:
- **Good:** all four moments read together (handshake at the craftsman porch, finished leaf bags, movers with the sofa, painter at the white fence with a homeowner's thumbs-up), plus a couple watching from a doorway. Golden-hour Redmond street, wet road, natural faces and hands. No readable text or brand logos at this size.
- **Why only the first 5s:** the camera pushes in and moves right. The porch handshake starts leaving the frame around 2s and is gone by 4s, and by 10s the leaf bags are gone too. The last frame looks nothing like the first, so the full 10s can't loop. The 5s loop keeps the other three moments in view the whole time.
- **Check before shipping:** the printed marks on the leaf bags; small blank name-tag patches on the movers' and the young man's shirts; the young man touching his face during his handshake (around 4s), which plays again in reverse in the loop. Faces are clear, so Sebastian approves.
- **Built:** [[Footer Scene]] (PR #33).
- **Use:** the footer scene card, muted, inline, lazy loaded, paused offscreen, poster under reduced motion. Never with names, quotes or a claim.
- The porch handshake is fully in frame for only about the first 1.5s of each pass (the camera move). If that matters, the fix is a new run with a static or slow sideways camera, which costs credits.
- Check the length of every encode with `ffprobe` before shipping: the first loop export was cut to 5s by an output `-t 5` and played forward only.
- The 3168×1344 still #2 is still in Sebastian's Downloads; the poster above is 1470 wide. Add the full-size still if the footer needs it sharper.

## Demo proof photo (approved 2026-11-24)
![[proof-bookshelf.webp]]

A finished bookshelf in a living room, used as the proof photo in the demo flow and in [[Product States v3]] → Proof ready. **Generated** (Sebastian, 2026-11-24). Approved for the how-it-works proof state only. In the repo at `public/demo/proof-bookshelf.webp`; vault copy at `09-Prototypes/product-states-v3/proof-bookshelf.webp`.

## Footer: night-sky strip, 4:1 (cleaned 2026-11-24)
The footer card's video (see [[Footer Scene]] and [[Landing Page]] → Footer). Made from the night-sky source clip; the montage moves to "The work" section.

![[night-sky-4x1.mp4]]

- **Files:** `assets/footer-night/night-sky-4x1.mp4` (H.264, 1.21 MB), `night-sky-4x1.webm` (VP9, 0.89 MB), `night-sky-4x1-poster.webp` (33 KB, use as the poster and for reduced motion). 1464×366, 24 fps, no audio.
- **Cleaned:** about 15 meteor streaks, including the repeating slow "falling star", removed by patching each streak area from nearby frames. Twinkle and the lake shimmer stay.
- **Loop:** 10 s ping-pong (forward, then reverse). No jump at the turnaround. At the restart the grain changes faintly for one frame (encoder keyframe); watch a few loops on a large screen before shipping.
- **Crop:** anchored to the bottom, keeping the horizon glow, mountains, treeline and lake reflection. If the footer copy needs more open sky, re-crop higher (y≈220) from the clean master in the work folder.
- **Check sheet:** ![[night-sky-4x1-check.png]]

## Prompt lessons (rounds 1–4)
- Put the no-print, no-logo rule first in the prompt. Then check every kept image at full size: patches, tags and tool brands slip through (Makita, Carhartt, Ford, "KIRKLAND").
- People: Nano Banana Pro first. Soul 2.0 printed fake brands on 5 of 7 shirts and turned most faces away.
- 3D objects: upload the style-anchor cube as reference #1 plus one character; "chunky, simplified, toy-like"; violet `#7C3AED` on ONE named part (rounds 1–3 used `#6625BB`; round 4 moved to the signal violet), everything else white, light grey and charcoal; "smooth surface, no pattern". Restate the hex every time.
- Ask for a natural dark foreground on one side (trees, a wall, a doorway that darkens toward the edge), not "the left 40% is near-black", which gives hard black panels.
- Nano Banana Pro at 21:9 sometimes adds a white letterbox: crop back to the exact ratio.
- Skies: horizon and hills in the bottom 20%, dark indigo above, so headlines sit on dark sky.
- UI copy in any generated image only from strings verified in the code ([[Voice in UI]]).
- Higgsfield rejects automated browsers (Cloudflare), so runs happen in Sebastian's own Chrome. Spend no credits without Sebastian's OK.
- The Unlimited trial ended on the evening of 2026-11-20. Every Higgsfield run now costs credits (a 10s Seedance 2.0 video is about 45). Check the Generate button reads Unlimited or 0 before each run: the toggle can switch itself off.
- Queues are slow: on Unlimited, a still sat queued for about 50 minutes and a 10s video was still processing after 45. Run the video first when time is short.
- Ask for one continuous scene: a still showing several moments can come back as a triptych with seams.
- Image-to-video: ask for a slow sideways move with no push-in, and keep every subject in frame for the whole clip. Otherwise trim it and loop it forward then reversed.
- What made footer v1 look AI-made: one wide tableau with everyone acting out a moment at once, golden-hour glow, posed smiles and a thumbs-up, and a gliding camera. What reads as real: one or two people per shot doing one ordinary thing, unaware of the camera; overcast daylight; a lived-in house; a locked-off or slightly handheld camera; short clips cut together.
- **Realism checklist (people photos and video):**
  - Name the camera: "candid documentary frame, 35mm at f/5.6, handheld, slightly off-centre".
  - Use flat overcast light, slightly underexposed, light grain, no colour grade.
  - Ask for ordinary bodies, skin texture, and worn gear and houses.
  - At most one face clearly visible, small to medium in the frame.
  - Video: about 5s per clip, one simple action, a still camera, no talking, no handshakes, no hands near the lens.
  - Compare models on one clip before making the rest.
  - Google Flow offers only 16:9 or 9:16, so keep heads, hands and the action between 25% and 75% of the height; the footer crops to 21:9 and 3:1.
  - Confirmed on 2026-11-22: the realism prompt in Flow produced footage that reads as real. A workwear chest patch still slipped through, so check every clip frame by frame for patches.
  - Video models duplicate people when a count word sits near the subject ("two bags" gave two identical rakers). Say "exactly one person, alone in the frame" and keep other counts to one.
  - One person per clip by default. Two people interacting on cue (a door held open, a goodbye wave) reads as staged and AI-made. When a shot needs a customer with a provider, film them from behind, both looking at the finished work, with one small natural gesture, no visible talking mouths, and two clearly different people.
  - In a montage, vary the action: at most two walking shots, as the bookends. Everything between shows hands-on work, each with a different task, setting and framing.
  - In the edit: hard cuts, matched colour, one even layer of grain.

Prompt template: [[Asset Prompt]]. Related: [[Taste Principles]] (rule 5)
