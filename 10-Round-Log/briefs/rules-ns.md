# North-star mode: what's allowed now (summary for builders)

The landing page is being rebuilt to match Sebastian's reference board (`/home/claude/vault-new/05-References/external/`: Airtasker become-a-tasker and trust-and-safety, DoorDash hero and Dasher split, Uber ride form and service cards, Flowform bento, dark Webflow bento, Pinverst footer). The previous page (round 3) was rated 4/10 by the founder: near-black, violet on one button only, no depth, tiny product crops, no AI demo. These rules replace the old restrictions for this page:

**Allowed and expected now**
1. **Violet as a field colour:** one or two flat violet (`#7C3AED` family, or the mark's deep `#3701E1`→`#4C1D95` range as flat fills) sections or blocks per page, like Airtasker's blue field or DoorDash's red. Still only one solid violet *button* per screen (on a violet field the primary button is white with violet text).
2. **Depth and layering:** opaque product cards float over photos and overlap section edges, with a dark elevation shadow, e.g. `0 24px 48px -12px rgba(0,0,0,.55), 0 2px 6px rgba(0,0,0,.35)`. Overlap offsets are deliberate (24/32/48px).
3. **Motion:** one scripted product sequence (the AI intake) plays once on load, with a visible pause control and replay; reduced motion shows the final frame. Product-state transitions (bubble appears, card row fills, quote arrives) at 200–320 ms.
4. **Type scale:** a display role 88–112px (Manrope 800, tight tracking) for 1–2 moments; section heads 56–72px, optionally with a muted second line; marketing body 18px.
5. **Product UI at real size:** chat at 15–16px body, cards readable without zooming, the quote card the largest product surface. Product UI must look like a real, shipped app (real strings from the product, real states), not wireframes.
6. **Composition variety:** no two sections share a composition (layered hero, people photo + floating status chips, bento of real UI, violet split field, full-bleed people band, framed footer scene).
7. **People at scale** in 3+ places, each in a real moment with product UI beside or over them.

**Still banned (real AI-slop tells)**
Gradient fills on buttons/cards/text, glows and blurred blobs, glass/frosted blur, sparkles and decorative AI icons, eyebrow labels in caps, accented/colour-highlighted words in headlines, arrows glued to button labels, ambient loops (except muted videos that pause offscreen), invented numbers/ratings/reviews/testimonials/press logos, generated people named or presented as real providers/customers, emoji as UI.

**Truth rules**
Copy from `/home/claude/vault-new/04-Surfaces/Landing-Copy-Deck.md` (new strings must be plain, true, and listed). Demo data is labelled "Example". Product facts: a customer describes a job; HustleXP's AI intake asks follow-up questions and builds the request; verified, insured local businesses quote; HustleXP reviews every quote before the customer sees it; the customer approves and pays at checkout (quote shows "Quote before tax", "HustleXP platform fee"; never state the fee %); the business does the work and sends proof photos; the customer confirms. Businesses only. Eastside Seattle: Redmond, Bellevue, Kirkland, Sammamish and Issaquah.

**Hygiene still required (pass/fail):** WCAG AA on rendered pixels, 44px targets, visible 2px `#B69CFF` focus, keyboard, reduced motion, phone first screen shows the action.
