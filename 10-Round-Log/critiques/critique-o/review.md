# Round O critique, plus suggestions for the next form

At 1440 and 390 against `?compare=before`. Mocks live in captures only (`scripts/`).

## 1. Critique

**Demo card: works; fix the head and the swaps** (side-demo-1440-a/-b, side-demo-390, shots/click-sched-done, shots/autoplay-1440)
- All four stages read clearly, and the height holds (516/528px). Scheduled is the best new state.
- **Crowded:** "Request · Scheduled" sits 30px above the active "Scheduled"; in autoplay they disagree for 3s.
- **Not smooth:** every step leaves the card blank for about 300ms. The incoming body waits 440ms, and the business row fades out and back in.
- **The gutter proof photo is repetitive:**
  - At 1440 it's the bucket hanging beside it in the clip.
  - It shows the job mid-way, while the other three jobs show results.
  - It's upscaled 1.5–2x.
  - No clip frame shows a cleared gutter (shots/gutter-frames).
- **Truncation is not acceptable:** "…2-story ho…" at 360, and the cleaning title at 360 and 375. The step gaps also shrink to 8px at 360, where "Scheduled Done" runs together.
- **Fixes:**
  - The stepper becomes the status; drop the status line (side-head-mock-390).
  - Crossfade with a delay of 120ms or less, and keep the business row fixed.
  - At ≤400px, the title goes to 14px with 8px padding (mocked: all four fit at 360 and 375).
  - Size the step labels to their content.

**Trust: good. Proof row: Merged, one step louder** (side-trust-nd-1440/-390, shots/merged-row, side-merged-mock-1440)
- Icons lead; the chips are off heads; both faces show at 390.
- Merged puts the claim, the evidence and a checkable source in one panel. From trust to services it measures 869px against 1,399 (1440), and 1,109 against 1,832 (390).
- At 1440 it reads as a footnote: one 100-character line, quieter than the photo chips. The "29" is just link text.
- **B-refined:** setting "10/10 everytime" and "hustlexp" in Geist 24 magnifies the informality, which is why this keeps scoring least premium. Julie's card is a third empty, and it brings the section back.
- **Verdict:** Merged answers enterprise trust.
- **Fix (mocked):** at ≥1024, "29" as a Geist 32 figure over its link, the quote at 20/28 within 46ch, the name below (+72px).

**Stills: clean** (side-stills-1440/-390, shots/stills-native, shots/stills-zoom)
- Both heads are whole with 60–90px of headroom, at 1:1 pixels (not softer).
- Nit: the trim's tape runs into the painter's bun (optionally, try frames at 4.2–5.0s).

**Regressions and flow** (shots/page-1440/-390, the builder's n2-vs-o)
- Nav, services, business and FAQ are at 0%. The hero differs only inside the card and on the demo line.
- **One regression:** N's footer "How it works" pointed to `#business` (the Businesses column), not to the removed section.
  - It's now "Demo" → `#demo`, a second demo link beside "Try the demo" → /demo.
  - **Fix:** restore it.
- The page is 23% (1440) and 27% (390) shorter. It reads clean, simple and modern, with the card as the only dense object.

## 2. Suggestions (ranked)

1. **Demo card: one status signal and an overlapped stage swap.** *[Keeps the card unlocked. Reverses round N's header B, which was Claude's pick, not a lock.]*
   *Why:* it ends the mismatch and the blank card.
2. **Lock Merged, retire B-refined, and step the row up on desktop.** *[Keeps the trust panel's proof row unlocked.]*
   *Why:* the proof sits under the claims, sourced and counted, without a separate section.
3. **A gutter "after" proof photo.** *[Asset, founder: a 4:3 phone-style shot from the ladder of a cleared gutter run, downspout open, no person, at 1200×900. Claude writes the prompt.]*
   *Why:* the default job ends on a result, not a repeat of the clip.
4. **Phone and link pass:** the titles fit at 360/375, even step spacing, and the footer link restored. *[Footer: link list only.]*
   *Why:* no clipped titles, and no two demo links going to different places.
5. **Start the production port after 1, 2 and 4:** a branch and a PR to Martin from the prod build (Merged baked in), with no merge or deploy. The gutter photo follows as one commit.
   *Why:* the locked sections held at 0%; what's left is local to the card.

None of the declined items is re-pitched.
