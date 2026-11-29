# Round N critique, plus suggestions for the next form

Against `?compare=before`, at 1440 and 390, every variant. Mocks are injected into captures only (`scripts/`).

## 1. Round N's changes

**Icons: good family; fix two icons and the 1x hinting** (side-icons)
- Lavender line plus one violet face cut on the bolt's slant: one set, in the mark's colours. Stripe-style duotone, not clip-art; crisp at 2x.
- At 1x, 18–20px blur: the 1.75px stroke sits off-grid (4.9, 19.1), so reviewed's check merges into its face and rec's lines fuse (rec ships at 18px).
- Weakest: **neighbors**, the 32px lead. Two objects, top-right heavy, bubble filled solid (breaks the half-face rule).
- **Insured:** the bolt is its only face (3.3:1) and reads as "power", not "cover".
- **Fix:** snap edges to whole pixels; a 20px master at 2px stroke; rec at 20px; neighbors redrawn as one house with a speech facet cut in.

**Nextdoor: B** (side-nextdoor-1440/-390, side-trust-nd-1440)
- A is round M plus a boxed rail: the rejected big quote stays the focal point; four icon wells read as a template feature list.
- B is the Linear/Vercel testimonial grid, with a source and a date on every card.
- B's costs:
  - the third card is about 60% empty;
  - Dennis appears twice;
  - the phone section is 1,100px;
  - the promise row repeats the trust section 265px above it.
- **Fix (mocked):** put Dennis's two posts in one card dated 19 Jun and 2 Jul ("2 posts"), leaving two equal cards. Phone height becomes 1,006px, or about 850px without the promise row.

**Demo header: B** (side-header-1440/-390)
- The product's cards open on content, with one status signal (Product States v3).
- A keeps round M's tinted band plus a logo: still a branded widget. "New request" is the business side's label (#11), sitting over a chosen quote.
- **B's bug:** at rest it reads "Request · Quoted" above "Quote chosen".
- **Fix (mocked):** the status runs Draft → Quoted → Chosen.

**Services: good**
- Geist titles (24/30px) match the section heads; eight equal 44px chips.
- "TV and fixture mounting" wraps to two lines from 360 to 768px.
- **Fix:** in two columns, let TV and "Describe your task" span the row (side-chips-390).

**Montage stills: half a second beat** (side-montage-1440, side-beat-390, shots/stills-zoom)
- At 1440, details after the wide film add rhythm; no logos or text.
- But all three are the film's own shots, and the rake sits under its own poster frame (same man, lawn). It is also the softest: 704px upscaled to 864, smeared tines.
- On phone the tiles are 114×142 portrait crops, and the paint crop shows only wall and tape. `sizes` (31vw) ignores the cover crop, so a 3x phone upscales the 432px file 1.75×.
- **Fix (mocked):** swap the rake for a 1:1, warm-graded crop of the fence clip's new boards, ordered wash, paint, fence. On phone, use a 16:9 snap row at about 78vw with matching `sizes`, or show the film alone.

## 2. Suggestions for the founder's form (ranked)

1. **Nextdoor B, finished:** Dennis in one dated card, two equal cards.
   *Why:* the testimonial grid answers "enterprise trust"; A keeps the rejected big quote.
2. **Demo header B, with the status in sync.**
   *Why:* it reads as the product. A puts a business-side word over a chosen quote.
3. **Trust icons in the trust section.** *[Unlocks trust]* Lead its three titles with the icons and put them on the photo's two chips. Then drop Nextdoor's promise row.
   *Why:* two different shields sit 265px apart and every promise is said twice; phone Nextdoor falls to ~850px.
4. **Icon pixel pass and a new neighbors icon.**
   *Why:* crisp on 1x screens; the weakest icon currently leads the section.
5. **Link the source.** *[Asset: the Nextdoor business-page URL]* Set `NEXTDOOR_URL`.
   *Why:* a checkable source is the strongest proof that adds no claim; the hook is built.
6. **Fence for rake; 16:9 phone row.** *[Assets later: new clips replace all three]*
   *Why:* removes the poster repeat and the softest still.
7. **Chip spans at two columns.**
   *Why:* no two-line pill from 360 to 768px.

No declined item is re-pitched.
