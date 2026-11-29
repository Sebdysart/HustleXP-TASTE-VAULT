# Critique for round I: section-by-section against the reference vault

The founder rates round H 7/10 and wants 9.5: "very premium, reference-board caliber." Previous rounds were judged against the 10-image board only; the 87 section references the founder's browser agents collected were barely used. Your job: compare every section of round H with its specific references, side by side, and write the gap list a builder will execute. You do not edit the page.

Page: `/home/claude/vault-new/09-Prototypes/north-star-v2/h/index.html` (serve with Playwright request routing; Chrome at /usr/bin/google-chrome; `?poster` freezes motion for stills). Rules the page must keep: `/home/claude/north-star/rules-ns.md`. Copy and founder decisions: `/home/claude/vault-new/04-Surfaces/Landing-Copy-Deck.md` (locked headline, generated imagery, dark system, Archivo + Manrope, violet from the mark).

References (`/home/claude/vault-new/05-References/`; `landing/` has 1440 and 500 widths, `external/` is the founder's board, `landing/motion-*.mp4` are interaction clips):
| Section | References |
|---|---|
| Nav + hero (AI demo, input, chips, video, quote card) | ref-hero-airtasker, ref-hero-doordash, ref-hero-uber, ref-hero-thumbtack; external doordash-home-address-hero, uber-home-ride-form, airtasker-become-tasker; motion-doordash-address-focus, motion-uber-pickup-focus |
| Services | ref-services-uber, -thumbtack, -taskrabbit, -angi; external uber-explore-service-cards |
| How it works | ref-howitworks-airtasker (1-3), -stripe, -linear, -ramp, -mercury; motion-stripe-checkout-ui |
| People/video band, media | ref-media-apple, -figma, -square; motion-figma-media-band; external flowform-studio-bento, pin7-webflow-agency-dark-bento |
| Trust + Nextdoor proof | ref-trust-thumbtack, -wise, -mercury, -bark; ref-truststrip-chime, -opendoor, -wise; external airtasker-trust-safety, doordash-dasher-safety-split |
| For businesses | ref-business-doordash, -uber, -square, -thumbtack |
| FAQ | ref-faq-stripe, -ramp, -wise; motion-stripe-faq-open |
| Footer | ref-footer-linear, -mercury, -moov, -stripe; external pinverst-illustrated-footer-frame |
| Nav menu | motion-linear-nav-menu, motion-moov-nav-menu, external moov-mega-menu |

Also read `05-References/Landing-References.md` and `Reference-Board.md` for what each reference was collected for.

## Method
For each section: screenshot ours at 1440 and 390, place it beside its two closest references at the same width (one image per section, saved to `/home/claude/north-star/critique-i/side-<section>.webp`), and look hard. Measure, don't guess: type sizes, line lengths, spacing rhythm, radii, how many elements, image-to-text ratio, how the product UI is drawn, how depth is made, motion timing from the clips.

**Nextdoor proof (founder: "this part is terrible, shouldn't it have Nextdoor-style UI?").** Spec how it should look as real posts in a neighbourhood feed: avatar circle, name, neighbourhood · date, the post body at reading size, recommendation tags, a "Recommended on Nextdoor" text link to the business page. Built in our dark system; no Nextdoor logo, wordmark artwork or brand green (standing rule: no real brand logos). Quotes stay verbatim with the existing "…" cuts. Look at how Thumbtack and Bark present reviews.

## Output: `/home/claude/north-star/critique-i/gaps.md`
- Per section: score /10 against its references, the 3 to 6 largest gaps, each as a concrete fix a builder can do (selector-level or measurements, e.g. "service tiles: 4 columns at 1440 with 1:1 photo tops, 20px radius, 15px label; today 6 tiny chips").
- Then one ranked list: the 15 fixes that would move the founder's score most, highest first.
- Gaps that need assets we don't have: list separately and don't count against code fixes.
Be blunt. No praise paragraphs. Keep it under 1,500 words plus the images.

Hard rules: write only in `/home/claude/north-star/critique-i/`. No git, no publishing, no spending.
