---
tags: [hustlexp, design, references]
---
# Reference Board

> **This board is the bar for the landing page** ([[North Star Mode]], 2026-11-24). Read it for richness (layers, colour fields, type scale, people, product UI at real size), not only structure. The "Leave" notes below that remove look rather than tells are superseded.

Sebastian's proven-UI references (2026-11-19). Target bar: **as sophisticated as Uber, DoorDash and Moov.** Images live in `05-References/external/`. For the landing page section by section (hero, trust, services, how it works, media, for businesses, FAQ, footer, motion), see [[Landing References]].

Read these for **restraint and structure**, not for colours or layouts to copy. Several rows below were written before v3 (upgrade in place); where a row suggested a light page, a flat violet field or a new hero form, v3 replaced it ([[Taste Principles]] → Rejected directions).

## What all of them share
1. **One flat brand colour, no effects.** DoorDash red, Airtasker blue: flat fills, no gradients, no glows. For us: flat `#7C3AED` for the one primary action on the dark canvas.
2. **Loud headlines, quiet body.** Short, heavy, tight. For us: Manrope 800.
3. **Real people doing the work, holding the brand.** The DoorDash bag is in the photo. The brand color appears inside the picture, not painted over it.
4. **Product UI is the illustration.** Floating cards show real product states: "Job completed · 2m ago", "Payment released", "Payment received $179".
5. **Pill buttons.** Fully rounded, solid fill, one per section.
6. **Plain-spoken promises with fine print right under them.** "$0 delivery fee on first order" / "Other fees apply".
7. **Organized, not decorated.** Moov's menu is icon + title + one line, in a grid. Nothing glows.

## Each reference
| File | What to steal | Where it applies in HustleXP | Ignore |
|---|---|---|---|
| ![[doordash-home-address-hero.png]] | The hero is one input and nothing competes with it. Fine print under the headline. Real product photography at the edges | /get-help: the composer stays the centrepiece, without glow; one line of fine print | The flat brand field and white pill (superseded by v3); food props; all-caps headline |
| ![[doordash-dasher-safety-split.png]] | Bold split: full-bleed photo of a worker with branded gear, hard diagonal edge, flat pale color field, heavy headline in a deep brand tone, one pill CTA | Provider / "For businesses" pages, trust sections | Over-saturated grading |
| ![[airtasker-trust-safety.png]] | White page, condensed navy headline, cut-out photo with brand-color hand-drawn flourishes, floating status chips, icon + title + body + "read more" list | Trust & safety section; how payment release works | Their "5.0 Overall Rating" card: we don't show ratings we don't have |
| ![[airtasker-become-tasker.png]] | Flat blue band, condensed white headline, plain checklist, photo with product cards floating over it (payment received, earnings chart), one lime accent chip | Provider recruiting page; Provider OS marketing | "Thousands of job opportunities" claim style: only verified numbers |
| ![[moov-mega-menu.png]] | Dark, muted navigation menu: icon + title + one-line description, grouped under small headings, a product tile on the left. Cloned and measured in [[Kit Lab 1]] | Site nav "Get help" and "For businesses" menus; Provider OS nav | Nothing, this is the quiet bar to hit |
| ![[flowform-studio-bento.png]] | Bento grid of photo cards with short titles, light refined type, generous whitespace, frosted cards over photos | Service category grid, case/job showcase | Thin light-weight headlines (wrong voice for us), heavy glassmorphism |
| ![[pinverst-illustrated-footer-frame.jpg]] | Footer as a framed card: a subtly living scene that fades into simple link columns | Site footer: a Redmond street at golden hour with happy customers and providers together, finished jobs around them (prompt: `claude/footer-video-chrome-agent-prompt.md`) | An empty scene (rejected); an illustrated style that reads as generated; motion that never stops (pause offscreen, poster for reduced motion) |

![[pinverst-illustrated-footer.mp4]]

## Pinterest pins (Sebastian, 2026-11-19)
These came with the earlier light-site idea, which was rejected. Still useful for night-sky imagery (2, 3, 5), dark cards that hold real UI (7), and pin 4 as the anti-example.

| File | Take | Leave |
|---|---|---|
| ![[pin2-purple-sky-clouds.jpg]] | Best night-band mood: deep violet sky fading to a soft horizon. Calm, photographic, one idea | Using it on more than one band |
| ![[pin3-purple-galaxy.jpg]] | Sky depth and color range for the night band | Busy full-screen star noise behind text |
| ![[pin1-violet-rain-starfield.gif]] | Motion idea for the night band only: slow falling light, very low density | Running it everywhere, or behind forms |
| ![[pin5-violet-aurora-glow.jpg]] | Horizon glow at the bottom edge of a night hero, light rising toward the content below | Blurred blobs as section backgrounds |
| ![[pin6-violet-grain-gradient-poster.jpg]] | Fine grid lines and confident type layout on a poster | Grain + gradient as a brand texture (the most common AI look) |
| ![[pin7-webflow-agency-dark-bento.jpg]] | Dark bento where every card holds real UI (code, search bar, layers panel). Hairline borders, aligned grid | Sparkle icon above the headline, glow-only cards |
| ![[pin4-dark-bento-pink-glow.jpg]] | Card grid structure and spacing | Glowing button, neon pink, planet render, sparkles: all slop tells |

## Uber (Sebastian, 2026-11-19)
| File | Take | Where it applies | Leave |
|---|---|---|---|
| ![[uber-home-ride-form.png]] | Short sentence-case headline, one solid button plus one underlined text link, real people in photos, nothing decorative | The primary/secondary pairing on Home and /get-help | The stacked What/Where form on /get-help (superseded by v3: the composer stays) |
| ![[uber-explore-service-cards.png]] | Flat black page, flat dark-grey cards, title + one line + one action, one consistently lit 3D object per card | The service browser with our 3D trade characters | The sparkle stars on "Rental Cars" |

**What Uber adds to the picture**
- Dark can be sophisticated when it is **flat**: pure black, dark grey cards, white text, no glow at all. That's different from the atmospheric night band.
- Headlines don't have to be condensed: Uber uses a wide, geometric bold in sentence case. Manrope 800 with tight tracking is already close to this.
- 3D renders are fine when they are one consistent system (same lighting, mostly neutral, one accent color). This supports keeping our trade characters, held to that bar.
- One input shape per surface. Ours stay at the repo radii ([[Shape and Depth]]).

