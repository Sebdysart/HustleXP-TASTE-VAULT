# Live site capture: nav and sign-in buttons (round L research)

Captured 2026-11-24 from https://www.hustlexp.app/ and https://www.hustlexp.app/sign-in with Playwright + Chrome (`/usr/bin/google-chrome`), DPR 2. Values are **computed styles from the live pages** (`live/computed.json`), cross-checked against the source on `origin/main` @ `fbd4435` (file:line given). Scripts: `scripts/live_probe.py`, `scripts/live_styles.py`, `scripts/live_scroll.py`, `scripts/live_recap.py`.

Images (all in `live/`):
- First screens: `home-1440.png`, `home-390.png`, `signin-1440.png`, `signin-390.png`
- Nav strips: `nav-home-1440-top.png` (over the hero), `nav-home-1440-scroll{0,200,400,700,1200}.png`, `nav-signin-1440-top.png`, `nav-home-390-top.png`, `nav-home-390-menu-open.png`, `nav-signin-390-menu-open.png`
- Sign-in cluster: `signin-buttons-1440.png`, `signin-buttons-390.png`
- State crops (default / hover / focus): `crops/glassbtn0-*` (Google), `crops/glassbtn1-*` (Apple), `crops/glassinput-*`, `crops/idtoggle-*` (phone toggle), `crops/arrow-*` (submit arrow), `crops/navcta-{home,signin}-1440-*`, `crops/navlink-*`, `crops/navsignin-*`, `crops/navtoggle-*-390-*`

The only webfont loaded on both pages is **Manrope variable, 200–800** (`document.fonts`).

## 1. Nav

### Geometry (1440)
| Part | Value |
|---|---|
| Header | `position: sticky; top: 0; z-index: 50`; height **73px** (72px bar + 1px bottom border) |
| Bar | `.hx-app-navbar-bar`: width 1180px centered (x 130), padding `0 28px`, min-height 72px (`index.css:2283`) |
| Mark | 44×44px at x 158, y 14; `border-radius: 10px; object-fit: contain`; hover lifts `translateY(-2px)` 180ms `cubic-bezier(0.22,1,0.36,1)` (`index.css:3674`) |
| Wordmark | "HustleXP", Manrope **800, 20px/28px, letter-spacing −1.1px (−0.055em)**, `#f7f5f9`; 10px gap after the mark (`Brand.tsx:26–30`) |
| Links | 24px left margin after the wordmark, 2px gap, each link `padding: 0 10px`, min-height 44px; Manrope **650, 13.12px (0.82rem)/21px**, `rgba(246,244,248,0.8)` (public-nav override `index.css:11024`) |
| Link run | Get help 73px · For businesses 114px · Demo 56px · About 59px · Blog 48px; total 358px, x 319→677 |
| Right cluster | 20px gap: "Sign in" (same link style but `rgba(245,242,247,0.68)`, 42.6×44) then the CTA |
| CTA "Post a task" | **114.8×40px**, `padding: 0 20px`, `border-radius: 8px`, 1px border, Manrope **600 14px/20px** white, min-width 109px; right edge x 1282 (`Navbar.tsx:2172–2193`) |

The copy deck says the nav button should read "Describe your task"; the live nav still says "Post a task".

### Fill, border and scroll behavior
| State | Header | Bottom edge | CTA |
|---|---|---|---|
| **Home, over the hero** (`data-hx-over-hero="true"`) | `background: transparent`, border `transparent`, no shadow (`index.css:11034`) | `::after` gradient streak at opacity 0 | Translucent dark: `background: rgba(10,8,16,0.46)`, `border: 1px solid rgba(255,255,255,0.30)`, no shadow (`index.css:11046`) |
| **Home, scrolled past the headline** | `#0b0a0f`, `border-bottom: 1px solid rgba(255,255,255,0.05)`, `box-shadow: 0 12px 30px -26px rgba(0,0,0,0.9)`; 280ms fade (`index.css:11127–11140`) | `::after` at opacity 0.32 | Violet: `#6d28d9`, `border: 1px solid rgba(139,92,246,0.5)`, `box-shadow: inset 0 1px 0 rgba(255,255,255,0.12)`; 300ms `cubic-bezier(0.4,0,0.2,1)` |
| **Every other page** (sign-in) | `#0d0c12`, `border-bottom: 1px solid rgba(255,255,255,0.055)` (`index.css:3500`) | `::after` at opacity 0.62 | Violet, as above |

- **Trigger:** the bar stays transparent while the hero `h1`'s top is more than 8px below the header's bottom (`Navbar.tsx:300–345`, rAF on scroll). Measured flip: between scrollY 180 and 240 at 1440 (h1 top 277px), and between 240 and 320 at 390 (h1 top 371px). `data-scrolled` (scrollY > 12, `Navbar.tsx:496`) flips together with it on home.
- **Bottom edge** (`index.css:3511`): a 1px `::after` at `bottom: -1px`, `linear-gradient(90deg, rgba(104,31,191,0.32) 0%, rgba(123,42,215,0.24) 14%, rgba(178,94,239,0.16) 30%, rgba(255,255,255,0.065) 48%, rgba(255,255,255,0.04) 70%, transparent 100%)`. It's a violet-to-clear hairline that fades left to right. It's a gradient, but a 1px one.
- No blur on the bar (`backdrop-filter: none`).

### Link and CTA states (1440)
| Element | Hover | Focus (keyboard, `:focus-visible` confirmed) |
|---|---|---|
| Nav link | color `#fff`, `translateY(-1px)` 180ms; a 2px underline at `bottom: 3px` grows `scaleX(0→1)` 240ms, `linear-gradient(90deg, #5b18bb, #852edc 48%, #b967f2 78%, #d7aeff)`, opacity 0.9, radius 999 (`index.css:3557–3581`) | `outline: 2px solid #7c3aed; outline-offset: 2px` |
| "Sign in" | color `rgba(255,255,255,0.97)`, same lift and underline | same violet outline |
| CTA over hero | `rgba(10,8,16,0.64)` fill, border `rgba(255,255,255,0.5)` | `outline: 2px solid rgba(255,255,255,0.8); offset 2px` |
| CTA violet | `#7229dc`, border `rgba(167,139,250,0.7)` | `outline: 2px solid #a78bfa; offset 2px` |

### Phone (390)
- Bar `padding: 0 20px`, mark **36×36** (radius 10), same 20px/800 wordmark; header still 73px.
- Menu toggle: **44×44**, `border-radius: 8px`, `border: 1px solid rgba(255,255,255,0.1)`, `background: rgba(255,255,255,0.035)`, lucide `menu` 20px, stroke 2, white. Hover `translateY(-1px)`; focus `outline: 2px solid #7c3aed; offset 2px`.
- Open menu (`nav-home-390-menu-open.png`): panel `#0b0a0f`, `border-top: 1px solid rgba(255,255,255,0.07)`; links 44px rows, Manrope 600 14px, `rgba(255,255,255,0.74)`, radius 7, padding `8.8px 12px`; full-width "Post a task" 44px, `#6120c6`, `border: 1px solid rgba(191,118,255,0.18)`, `inset 0 1px 0 rgba(255,255,255,0.075)`, 750 13.12px, plus a skewed flat facet `::before` `rgba(196,126,249,0.075)` (`index.css:3631–3672`).

**Summary of the "minimal" nav:** one 72px row, a 44px mark plus a 20px heavy wordmark, five 13px/650 links at 80% white with no separators, a 13px "Sign in" text link, and one 40px button with an 8px radius. No fill over the hero. After scroll it becomes a near-black bar with a 5%-white hairline and a faint violet-to-clear edge.

## 2. Sign-in buttons ("Continue with" Google / Apple, and the email field)

All four controls share one material, "smoked glass" (`index.css:9022–9335` for the shared body, rim, sheen and button; `9344–9418` for the input; `9569–9645` for the arrow; `9653–9720` for the phone toggle; `9727–9768` for focus and reduced motion; `9775–9915` for the sign-in-only hover override). An older version of the same material at `index.css:8286–8640` is overridden by these rules. Markup: `SignIn.tsx:491–540`.

### "Google" / "Apple" (`.hx-auth-glass-button`)
| Property | Computed value |
|---|---|
| Size | Google **115.7×46**, Apple ~96×46 (min-height 46px), `padding: 0 19.2px` (1.2rem), `gap: 8.8px` |
| Radius | `999px` (full pill) |
| Type | Manrope **700, 14px, line-height 1**, `rgba(255,255,255,0.92)`, no tracking |
| Icon | 18×18px, `currentColor`: **monochrome white** Google "G" and Apple logo, not the brand-colored G |
| Fill | **Yes, a gradient**: `linear-gradient(-75deg, rgba(255,255,255,0.012) 0%, rgba(0,0,0,0.19) 42%, rgba(0,0,0,0.29) 56%, rgba(255,255,255,0.01) 100%)` over `rgba(2,2,5,0.28)`. A diagonal dark band across a near-clear black: the backdrop shows through. |
| Blur | `backdrop-filter: blur(13px) saturate(126%)` (this is glass) |
| Border | `1px solid rgba(255,255,255,0.105)` |
| Box-shadow (em-based, at 14px) | `inset 0 1.75px 1.75px rgba(255,255,255,0.048)` (top inner highlight) · `inset 0 -1.75px 1.75px rgba(0,0,0,0.52)` (bottom inner shade) · `0 3.5px 1.75px -1.75px rgba(255,255,255,0.095)` (light lip under the bottom edge) · `inset 0 0 1.4px 3.08px rgba(0,0,0,0.18)` (inner rim darkening) · `0 6.44px 17.5px -8.68px rgba(0,0,0,0.92)` (tight drop shadow). Source: `inset 0 .125em .125em …, inset 0 -.125em .125em …, 0 .25em .125em -.125em …, inset 0 0 .1em .22em …, 0 .46em 1.25em -.62em …` |
| `::before` (rim light) | A 1px ring (`padding: 1px` + mask `content-box` xor) filled with `conic-gradient(from -75deg, rgba(255,255,255,0.46) 0deg, rgba(255,255,255,0.05) 17deg, transparent 28deg 144deg, rgba(255,255,255,0.34) 180deg, rgba(255,255,255,0.04) 197deg, transparent 214deg 340deg, rgba(255,255,255,0.46) 360deg)`, so only the upper-left and lower-right of the rim catch light; `inset 0 0 0 0.5px rgba(0,0,0,0.55)`; opacity 0.7 |
| `::after` (sheen) | `linear-gradient(-45deg, transparent 0 37%, rgba(255,255,255,0.035) 42%, rgba(255,255,255,0.105) 48%, rgba(255,255,255,0.032) 53%, transparent 59%)`, `background-size: 210%`, `mix-blend-mode: screen`, opacity 0.68 |
| **Hover** (fine pointer) | Body fill and blur unchanged; `translateY(-1px)`; border → `rgba(255,255,255,0.16)`; lip → 0.12; drop → `0 0.6em 1.4em -0.6em rgba(0,0,0,0.95)`; the rim's conic angle turns −75°→−125° (520ms, `@property`); a second 105° reflection band (`rgba(255,255,255,0.07/0.12/0.07)`) sweeps across once in 900ms (`index.css:9827–9877`) |
| **Active** | `translateY(0) scale(0.985)` with deeper inset shade |
| **Focus** | `outline: none`; border `rgba(208,171,255,0.5)`; `0 0 0 3px rgba(124,58,237,0.11)` ring; inner highlights kept (`index.css:9892`) |
| Reduced motion | No transforms, no transitions, no sweep |

### Email field and its two round controls
| Control | Values |
|---|---|
| Field shell `.hx-auth-glass-input` | 496×58px pill, `padding: 0 10px`, `gap: 12px`; fill `linear-gradient(-75deg, rgba(255,255,255,0.009), rgba(0,0,0,0.15) 43%, rgba(0,0,0,0.235) 57%, rgba(255,255,255,0.008))` over `rgba(2,2,5,0.24)`; same rim and sheen; shadow `inset 0 2px 2px rgba(255,255,255,0.04), inset 0 -2px 2px rgba(0,0,0,0.5), 0 4px 1.92px -2.24px rgba(255,255,255,0.075), inset 0 0 1.44px 2.88px rgba(0,0,0,0.15), 0 6.72px 19.2px -10.72px rgba(0,0,0,0.94)`. Hover: rim angle −102°, sheen slides. Focus-within: border 0.14, blur drops to 8px, adds `inset 0 0 .055em .1em rgba(255,255,255,0.06)` and `0 0 0 3px rgba(124,58,237,0.045)` |
| Input text | Manrope 400 16px, `rgba(255,255,255,0.94)`, placeholder `rgba(255,255,255,0.31)`; no visible input box |
| Phone toggle `.hx-auth-identifier-toggle` | 44×44 circle, same glass, lucide `phone` 17px at `rgba(255,255,255,0.62)`. Hover: `linear-gradient(rgba(255,255,255,0.086), rgba(139,58,224,0.055))`, border 0.15, white icon, lift 1px. Focus: border `rgba(208,171,255,0.5)` + 3px ring 0.11, outline-offset 3px |
| Submit arrow `.hx-auth-arrow` | 44×44 circle, same glass, lucide `arrow-right` 18px at `rgba(255,255,255,0.78)`. Hover: white, border 0.15, lift 1px, lip 0.16, inner white rim 0.075. Focus as the toggle |

### Around them
- "Continue with": Manrope 600 12px, `rgba(255,255,255,0.65)`, 16px above the buttons; 12px gap between Google and Apple.
- "or" divider: 1px lines `rgba(255,255,255,0.09)` and "OR" in 10px/700, uppercase, 0.08em, `rgba(255,255,255,0.28)`.
- H1 "Continue to HustleXP": Manrope **800, 73.6px**, line-height 0.96, tracking **−0.055em**.
- The material only reads as glass because of the page behind it: a violet-indigo horizon glow and dark SVG ridges (`ProductSurfaces.module.css:104–119`). On a flat dark card, the blur and the −75° band are almost invisible. What carries the look is the 1px conic rim, the top-highlight and bottom-shade insets, and the tight drop shadow.

## 3. Against the landing rules (`rules-ns.md`)
- **Glass:** `backdrop-filter: blur(13px)` on every sign-in control is banned ("glass/frosted blur"). On an opaque surface it has no visible effect, so it can be dropped with no change in look.
- **Gradients:** the −75° body band, the conic rim, the −45° sheen and the hover sweep are all gradient fills. The rim is a 1px ring, not a fill, but it is a gradient. The nav's 1px bottom streak and the link underline are gradients too.
- **Glow:** the focus ring (`0 0 0 3px rgba(124,58,237,0.11)`) is a soft halo, and it is also **too faint for our focus rule** (visible 2px `#B69CFF`). Keep our focus style if this material is adopted.
- Fine as is: the nav itself (transparent → near-black bar, 1px hairline, 8px-radius 40px CTA with a 12%-white top inner highlight) uses no glass or glow.
