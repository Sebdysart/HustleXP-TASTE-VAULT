# Poster core loop: design and engineering recon

**I changed nothing.** There were no edits, commits, builds or OTA updates, and I didn't touch the phone. A short timing summary is saved in the shared notes folder as `poster-core-loop-recon.md`.

**Not verified:**
- The Taste Vault isn't on this machine. I searched `C:\Users\Tester` and `D:\` six levels deep, so I couldn't read the Keep Register or the ssspin frames.
- `docs/design/NEXT_GEN_FOUNDATIONS.md` doesn't exist.
- I didn't measure frame rate on the iQOO Z6, because the phone was off-limits.
- I can't confirm that Skia 2.6.2 works with Reanimated 4.5.

## A. The current system

**Five parallel colour systems:**
- `productPalette.json:2-20`: canvas `#07070B`.
- `theme.ts:47-155`: `productColors`, `semanticTones` and `productV2Colors`.
- `signature/tokens.ts:9-92`: stage colours and a `layer` set.
- `features/solid/tokens.ts:6-25`: used by Home, the tab bar and auth.
- `v2Visual.tsx:16-23`.
- Light mode is still in the code (`theme.ts:6-29` `legacyColors`, `productTheme.tsx:8`), and `app.json:9` says "automatic" while `app.config.js:168` forces dark.

**Type:** Manrope 400–700. There are four type scales, and each has sizes below 15:
- `theme.ts:109-131`: 11, 13, 14.
- `type.ts:49-68`: 12, 13, 14.
- `solid/tokens.ts:27-42`: 13, 14.

Core screens hard-code sizes from 9 to 14:
- `intake/index.tsx` has 20 sizes, down to 10 at :2733 and :2877.
- `requests.tsx:299,312` uses 10.
- `draft/[id].tsx:1058` uses 12.
- `task/[id].tsx:960` uses 13.
- `ChatQuote.tsx:268-343` uses 11–14.
- `CustomerTaskActions.tsx:620,634` uses 10.

**Contrast (WCAG):**

| Text colour | Result |
|---|---|
| Primary `#F6F3FC` | 13.7–18.3, passes everywhere |
| Secondary `#B3ABBF` | 6.8 or higher, passes |
| `solid.muted` `#A8A3B4` | 6.1 or higher, passes |
| Metadata `#92889F` | 4.47 on `#301B50`, **fails** |
| Violet `#7C3AED` as text | 2.6–3.5, **fails on every surface** |
| `violetBright` `#8B5CF6` as text | passes only on bare canvas (4.75); 3.55–4.47 elsewhere |

Where violet text appears:
- the requests eyebrow at 10px (`requests.tsx:298`);
- `StatusPill` accent (`v2Visual.tsx:91-93`);
- `ObjectIdentity` context labels (`v2Visual.tsx:202`): the purple "Assembly & mounting · Request" line in D04, E02 and G04.

**Tap targets:** the tokens use 48–52. These are smaller than 44:
- Home "Build it step by step", 40 with no hit slop (`(tabs)/index.tsx:273`);
- `intake/index.tsx:2831`, 40;
- password reveal, 40 (`SignatureField.tsx:94`).

**Motion:** there is no single timing system.
- `core/motionTokens.ts` is imported only by `src/lab`.
- Production code has about 19 durations (80 to 1400 ms), 4 spring configs, about 11 curves, and uses both Reanimated and RN Animated.
- Reduced motion mostly uses `useReducedMotion()`, which reads once at start-up. The live listener (`motionTokens.ts:144-153`) is lab-only.
- `SecurityCheckIndicator.tsx:19` loops for 1.4 s and I found no reduced-motion check on it.

**Components and which core screens use them:**

| Screen | Components |
|---|---|
| Request (`draft/[id]`) | `ServiceIdentity`, `StatePanel`, `SignatureLinks`, `IconTile`, milestone |
| Task (`task/[id]`) | the same, plus `FactSheet`, `Timeline`, legacy `ui` Button |
| Checkout and intake | legacy `ui` kit only: `Button`, `Choice`, `Field`, `FlowPage` |
| Home | Solid kit (`SolidButton`) |

`AppHeader` is unused in the core loop; the header comes from `_layout.tsx:309-324`.

**Conflicts with the locked decisions:**
- **Purple filled primary buttons with a 12 px radius.** `ui.tsx:631,639,642` and `theme.ts:62`. Poster defaults to the legacy path (`ui.tsx:2360`). The white pill exists only in `SolidButton` tone `light`, which only auth uses.
- **Two strong buttons on one screen:**
  - Home: violet send plus white "Open task" (`index.tsx:277,290`).
  - G04: violet "Review completion proof" plus an outlined "Message provider".
- **Outlines.** About 56 `borderWidth` uses in 17 core files, including `StatePanel.tsx:50,58`, `ServiceObject.tsx:66`, `SignatureLinks.tsx:98`, and `PosterProposal.tsx:524-564`.
- **Tinted status cards.** `StatePanel.tsx:25-27`, `tokens.ts:71-80`, and amber at `draft/[id].tsx:1043`.
- **Icon tiles on every row.** `SignatureRow.tsx:21,44` and `SignatureLinks.tsx:44-47`.
- **Back is an arrow with no visible label.** `HeaderBackButton.tsx:19,29-34`.
- **No "Step X of N".** It is missing in intake, the builder and checkout. `StepProgress` renders "X of N" (`ui.tsx:1497`), and only `support/new.tsx:287` matches the format.
- **Greyed buttons that don't say what they need:**
  - Home send (`index.tsx:200`);
  - `intake/index.tsx:2173`;
  - `draft/[id].tsx:774`;
  - `TaskScheduleControls.tsx:211,266`.

  Good pattern to copy: `PosterProposal.tsx:290` ("Choose a date to continue").
- **Fee label.** "HustleXP fee" appears in:
  - `money.ts:19`;
  - `CheckoutPriceSummary.tsx:35,51,59`;
  - `quote/[draftId].tsx:657-658`.

  "HustleXP platform fee" appears only in the lab copy of Lift to pay. There is no UI for the first job having no fee: a zero fee would render as "HustleXP fee $0.00".
- **Light rule.** Wins use a flat violet flood (`milestone.tsx:84-89`). Rising light and an iridescent edge aren't implemented.
- **E02 text runs off screen.** I could see the overflow in the capture but didn't find the style line that causes it.

## B. What each core screen must show, and the real states

**States that exist in the code:**

| Area | Source | Values |
|---|---|---|
| Task | `TaskState` (`domain.ts:4`) | OPEN, MATCHING, ACCEPTED, PROOF_SUBMITTED, DISPUTED, COMPLETED, CANCELLED, EXPIRED (plus IN_PROGRESS, mapped from progress WORKING) |
| Quote | untyped string (`ChatQuote.tsx:212-245`) | draft, submitted, pending_business_verification, pending_ops_review, quote_ready, quote_send_ready, paid, rejected, superseded, withdrawn; plus client-side expired (`domain.ts:66-75`) |
| Tax / address | `addresses.ts:26-31` | RESOLVED, UNRESOLVED, NOT_TAXABLE, NOT_REQUIRED; reason ZIP5_ONLY |
| Payment | `paymentLifecycleGuidance.ts:43-110` | 17 states, including processing, authentication required, payment method required, refund in progress, refunded, reconciliation |
| Corrective work | `reworkApi.ts:4` | 8 states |
| Completion code | `useCompletionCode.ts:113` | active, locked, expired |
| Review | `businessReviews/api.ts:14-16` | 3 eligibility reasons |

**Each screen:**
- **D04, request waiting.** The customer is waiting for quotes and needs reassurance.
  - Shown now: the title, "Open request", the start date and a "Waiting for proposals" card. Everything else sits behind five rows (`draft/[id].tsx:562-583`).
  - Missing without tapping:
    - that every eligible business was notified;
    - that HustleXP reviews each quote;
    - the timing and address summary;
    - the quote count;
    - that nothing is booked until they pay.
  - Gap: the status panel renders nothing when the scope is unconfirmed and has no options (`:533`).
- **D05, address needs review.** Shown only when the address is UNRESOLVED (`DraftTaxAddressStatus.tsx:43`). The fix lives in a row; it should be a requirement sheet.
- **D10 and E02, after payment.** Both end at "Work continues in your task". These are redundant hand-off pages and could redirect.
- **E01/E08 and E02/E09, proposals.**
  - The cards are close to right.
  - The fee breakdown sits only on E03.
  - The legal name sits only behind the "Business details" disclosure (`CustomerBusinessDetails.tsx:16-29`) and isn't on checkout.
  - The client doesn't block an unverified business; that is left to the server flags `canAcceptQuote` and `canStartCheckout`.
  - **Insurance has no customer-facing UI at all.**
- **E11 and F01–F05, choose a date and pay.**
  - E11 already uses one primary action (`CustomerQuotePaymentStatus`).
  - Checkout has a "Quote details" disclosure and a "Payment options & help" section.
  - The payment states are mapped but phrased one by one.
- **G01, G03, G04, task.**
  - The headline comes from `taskOverview.ts:99-131`.
  - Seven or eight rows sit behind "Your task" (`task/[id].tsx:432-458`).
  - On G04, the agreed work, the appointment and the payment need to be on the first screen; today they are rows.
  - G15 holds a single cancel action.
  - G14 shows the task ID (`:610-612`).

**States with no design today:**
- a quote held in HustleXP review (`pending_ops_review` shows the raw string, `ChatQuote.tsx:223`);
- an unverified or uninsured business, at the moment of paying;
- the first job with no fee;
- NOT_TAXABLE and NOT_REQUIRED tax states;
- the task progress states TRAVELING and CLOSED;
- how a dispute ends;
- refunded and other task payment statuses (shown as raw sentence-cased text, `task/[id].tsx:654-668`);
- withdrawn and superseded quotes on D04 (they fall into "Waiting for proposals");
- E10, the appointment sheet: I couldn't identify which component renders it.

## C. The references, taken apart

I sampled frames every 50 ms from the source videos.

**1. Wallet steps (24.7 s)**
- **Anatomy:**
  - The top 40% is a full-bleed gradient that shows the current step.
  - Below is a list of steps. Finished steps shrink into small grey ticked lines, and the current step is the big title with an icon and body text.
  - One black pill sits at the bottom.
- **Motion:**
  - When a step changes, the gradient cross-fades in 250–300 ms (7.81→8.07 s and 10.48→10.78 s). At the same moment the old step collapses up and the new one rises in.
  - The pill shows a spinner for about 520 ms (9.96→10.48 s) before the step changes.
  - At the end, the gradient clears to plain. The text fades out in about 200 ms, then a green dot and "Your wallet is ready!" fade in over about 200 ms (22.1→22.5 s).
  - I saw no stagger longer than about 50 ms. Haptics can't be seen in a video.
- **Use it for:**
  - the request and task status zone;
  - the progress list: Sent → Quotes → Paid → Scheduled → Work → Proof → Confirmed;
  - the spinner-to-check pill.
- **Don't use it for:** settings, or the hue-per-step palette itself.

**2. Flood (3.8 s)**
- **Motion:**

  | Time | What happens |
  |---|---|
  | 0.04 s | Button pressed |
  | 0.09–0.35 s | Liquid rises from the button with a wavy edge |
  | 0.39–0.65 s | A diagonal ribbon sweeps across |
  | 0.69 s | The colour covers the whole screen |
  | 0.69–0.83 s | Fades to black while outline icons burst out |
  | about 0.8 s | "Nice work!" appears |
  | about 1.3 s | The burst has cleared |
  | about 2.5 s | Two ribbons have settled |
- **Use it only for:** the customer confirming the job is complete (G18 → completed).
- **Never use it for:** payment, sending a request, or errors.

**3. Morphing icon sheet (3.6 s loop)**
- **Anatomy:** a sheet with a grabber and a close button, a static title and one line of text, one icon tile, and a tinted Continue pill.
- **Motion:**
  - The icon changes about every 1.2 s.
  - Each change takes about 200 ms (0.54→0.75 s): the tile dips to about 0.9 scale while the glyph cross-fades, then settles with a small overshoot (about 0.86 s).
- **Use it for:** "finish these things first" asks, such as confirming the address (D05), adding a payment method, or verifying a phone number.
- **Caution:** the cycling must stop under reduced motion. Better still, show the current requirement statically and morph only when one is completed.

**4. Onb-13** (read from the artifact's CSS)
- **Anatomy:**
  - A charcoal radial background, from `#25292D` to `#0E0F11`.
  - A dark sheet `#17191C` with a 30 px radius and a grabber `#3A3D42`.
  - Grey fills `#25282C` and `#222529` with no outlines.
  - A white pill `#F5F5F7` with `#111114` text, 58 px tall, 18 px bold.
  - The disabled pill is `#2A2D31` with `#8E8E94` text.
  - A selected option inverts to a white fill with dark text.
  - A 15 px "Step" label with dash bars, and a labelled Back pill 44 px tall.
  - Chat bubbles: the bot's are `#25282C`, the customer's are `#F5F5F7`, text 17/23.
- **Motion:**
  - The sheet moves in 560 ms on `cubic-bezier(0.2,0,0,1)`.
  - Bubbles use a 640 ms overshoot curve, `cubic-bezier(.34,1.4,.5,1)`.
  - The pill glows ("lit") at commitments.
  - A reduced-motion rule turns everything off.
- **Conflicts inside Onb-13 itself:**
  - Its description calls for "a large glossy violet orb character" that talks, which the no-hero decision rules out.
  - It has a light variant.
  - The bubble overshoot isn't bounce-free.

**5. ssspin:** unverified. I only have the brief's description: a charcoal top, a sheet with a grabber, grey fills and one pill. That matches Onb-13's texture.

## D. Conflicts with locked decisions (options and a recommendation)

1. **Colourful gradient zone vs dark-only charcoal.**
   - (a) Violet light rising from the bottom of a charcoal zone, brightness tied to the stage: premium and on brand, low cost.
   - (b) A neutral charcoal zone with a small violet stage glyph: clearest and cheapest, least premium.
   - (c) A muted colour per stage: clearest stage signal, but off brand and harder to keep accessible.
   - Recommend (a).
2. **White bottom sheets vs dark only.**
   - (a) Dark sheet `#17191C`, as in Onb-13 variant C.
   - (b) White sheet only for the checkout or payment moment.
   - Recommend (a). White breaks the "dark only" rule and Lift to pay's look.
3. **Cyan, orange, pink and green vs violet.**
   - (a) Violet only, with green kept for success ticks: a green dot passes contrast at 9.8 or more.
   - (b) A two-tone violet plus warm amber for "needs you".
   - Recommend (a) plus amber only for requirements.
4. **Full-screen flood vs the light rule.**
   - (a) Flood only on job confirmed, in violet rising light, with an iridescent edge as the win.
   - (b) No flood: an iridescent edge on the status zone plus a check.
   - (c) The flood with confetti icons.
   - Recommend (a). Drop the icon burst, because no character or emoji imagery is allowed.
5. **Large top visual zone vs no hero.**
   - (a) A status zone of at most 30% of the screen that carries real information: stage, next action, progress.
   - (b) No zone, just a header.
   - Recommend (a). It isn't a hero if it states the status.
6. **Onb-13's talking orb vs no mascot.** Keep the language, drop the orb. This needs a founder confirmation.

## E. Feasibility on this stack

**Reanimated only, so they can ship over the air:**
- the status-zone colour cross-fade (`backgroundColor` and `opacity`);
- the progress list collapsing and ticking (`LinearTransition` with springs at `dampingRatio: 1`);
- the spinner-to-check pill;
- the morphing icon (scale plus cross-fade);
- the sheet and grabber (Gesture Handler 2.32);
- a rectangle or rounded-blob flood, made with scale and clip.

**Needs a path renderer:**
- the liquid edge and ribbon of the flood;
- shaders (rising light, iridescent edge).

There are two routes:

| | WebView WebGL | Skia |
|---|---|---|
| How | Lift to pay v6 already runs a WebGL shader in a local `react-native-webview` (`liftToPay/README.md`, `LiftToPay.tsx:5,154`) and needs no new native code | `@shopify/react-native-skia`; Expo SDK 57 lists 2.6.2 |
| Ships | Over the air | New binary only |
| Notes | Lift to pay is wired only into the lab today | Its docs say Reanimated 4 integration needs Skia 2.10 or later; compatibility of 2.6.2 is unverified. v3 needs New Architecture, `minSdk` 26 and a dev build |

Adding Skia changes the fingerprint runtime version (`app.config.js:218`), so it needs a store build. **Recommend:** reuse the WebView engine for the single win moment, and don't add Skia now.

**Reanimated 3 → 4 translation:**
- `runOnJS` becomes `scheduleOnRN` and `runOnUI` becomes `scheduleOnUI`. `runOnJS` is still used at `ui.tsx:40`, `AuthHandoffHost.tsx:4` and `AuthStage.tsx:5`.
- `useAnimatedGestureHandler` is removed.
- `withSpring` has no `bounce`. Use `dampingRatio: 1`. `duration` is now perceptual, and the spring actually runs 1.5 × the value.
- The CSS transitions API is available.
- Reanimated 4 needs the New Architecture, which is always on from SDK 55.

**Frame rate:** not measured on the Z6. Keep animations to `transform`, `opacity` and `backgroundColor`, and keep at most about 100 animated nodes (the Reanimated docs' figure for low-end Android). Try `ANDROID_SYNCHRONOUSLY_UPDATE_UI_PROPS`, and measure in a release build.

**Reduced motion:** promote the live `useLiveReducedMotion` from the lab and pass `ReduceMotion.System`. With reduced motion on:
- colour changes become instant;
- the flood becomes a static iridescent edge;
- the morph cycling stops.

**Interruptible, without queueing:**
- Drive everything from shared values and set the new target from the current value. Nothing is chained with timers.
- Commitments keep a flight guard. The pill's state comes from the server (idle, working, done, failed), not from durations.

**Store build vs over the air:** everything above ships over the air except Skia. Haptics should move to `performAndroidHapticsAsync`, which is already installed, so that also ships over the air.

## F. Proposed structure

**Anatomy 1: status zone plus a dark sheet**

```
D04 — request waiting
┌ ‹ Back                         Request ┐
│ [charcoal zone · faint violet light]  │
│ Waiting for quotes                    │
│ Sent to every eligible local business.│
│ HustleXP checks each quote first.     │
├──── grabber ──── dark sheet ──────────┤
│ ✓ Request sent           Nov 30       │
│ ● Quotes  0 so far                    │
│ ○ Approve & pay  · nothing booked yet │
│ ○ Work done                           │
│ Assemble an IKEA desk                 │
│ When   Flexible · next 2 weeks        │
│ Where  Seattle 98103 (address ✓)      │
│ Work   3 activities          See all  │
│ [ Share request ]  (secondary)        │
│ Delete · Contact support (text links) │
└───────────────────────────────────────┘

E09 / E03 — proposal open
┌ ‹ Back                        Proposal ┐
│ Business 236405 · Verified · Insured   │
│ Reviewed by HustleXP                   │
├──── sheet ────────────────────────────┤
│ Business price        $80.00          │
│ HustleXP platform fee  $8.00          │
│   (or: No fee — your first job)       │
│ Tax                    $8.30          │
│ Total                 $96.30          │
│ Window   Dec 10–13                    │
│ Work     1. Prepare 4×8 ft bed…  (wraps)│
│ Legal name shown before you pay       │
│ [ Message ]  Decline                  │
│ ███ Choose a date ███ (white pill)    │
└───────────────────────────────────────┘

G04 — completion proof ready
┌ ‹ Back                            Task ┐
│ Proof is in — check it                 │
│ Share your code only if work matches.  │
├──── sheet ────────────────────────────┤
│ ✓ Paid $87.39  ✓ Scheduled Dec 16     │
│ ● Proof submitted Nov 30              │
│ ○ You confirm  ○ Review               │
│ Agreed: 1. Mow the lawn (Lawn Care)   │
│ Business 236405 · Message             │
│ ███ Review completion proof ███       │
│ Photos · Activity · Help (one row)    │
└───────────────────────────────────────┘
```

G01 (scheduled) uses the same layout: the zone reads "Scheduled Dec 16, 9–11"; the sheet shows the progress list, then what was agreed, who, where and the paid amount. The pill is "Add to calendar", or no primary action at all.

**Anatomy 2: a single column**

```
‹ Back                 Request
WAITING FOR QUOTES   (15px label, stage glyph)
Assemble an IKEA desk           (28/700)
Sent to every eligible business; HustleXP checks each quote.
[grey fact block, no outline]
  Quotes   0 so far
  When     Flexible
  Where    98103 ✓
  Booked?  Not until you approve & pay
Progress  ●───○───○───○  Step 1 of 4
[ Share request ]
───────── sticky ─────────
███ (no primary action while waiting) ███
```

E09 and G04 follow the same order: label, title, fact block (with the full fee breakdown on E09), progress, then a sticky white pill.

**My pick is Anatomy 1.** It is closest to Onb-13 and the references, and the status zone carries the light rule. Anatomy 2 is cheaper and has more information density.

**Components:**

| Component | Props and states |
|---|---|
| `ScreenShell` | back label, title, step `{x, n}`, safe-area header backing (fixes B07 and M03) |
| `StatusZone` | `stage`, `headline`, `support`, `light: none \| rising \| win` |
| `Sheet` | grabber, `snap: peek \| full`, dark only |
| `FactRow` / `FactBlock` | label, value, `status: ok \| needs \| pending`, `onPress?`; no icon tile |
| `ProgressList` | `steps[{label, state: done \| current \| todo \| blocked, meta}]`, collapse and tick animation |
| `PrimaryPill` | `idle \| disabled(reason) \| working \| done \| failed`; spinner turns into a check; at most one per screen |
| `SecondaryPill` | grey fill |
| `TextAction` | text-only link for actions such as "Delete" or "Contact support" |
| `BottomSheet` | modal |
| `RequirementSheet` | `items[{icon, label, done}]`, morphing tile, one Continue |
| `EmptyState` | explains why it's empty and what happens next (D08, G10) |
| `CompletionMoment` | WebView WebGL; reduced-motion fallback is a static edge |
| `ChatBubble` | `bot \| me`, typing dots |
| `MoneyBreakdown` | business, HustleXP platform fee, tax, total, `firstJobNoFee` |
| `LiftToPay` v6 | existing component, with tap and keyboard fallback |

**Token changes:**
- **`productPalette.json` becomes the only palette.**
  - Charcoal `#0E0F11` base, sheet `#17191C`, fills `#222529` and `#25282C`.
  - Text `#F5F5F7`, with one secondary grey at 4.5:1 or better on every fill.
  - Violet for light and glyphs only; violet text uses `#C4B5FD`.
  - Success green and need-you amber.
- **`theme.ts`:**
  - Remove `legacyColors`, `lightColors`, `semanticTones` borders and v2 outlines.
  - One type scale with a 15 px minimum.
- **`motionTokens.ts` becomes the production system:**
  - Durations: 120, 240, 400, plus 600 for a win.
  - One curve: `cubic-bezier(0.2,0,0,1)`.
  - Layout springs at `dampingRatio: 1`.
  - The live reduced-motion hook.

**Migration order** (effort; all over the air unless marked):

| Step | Effort | Who |
|---|---|---|
| 1. Tokens and the shell/pill/fact/progress kit | M | design round |
| 2. Copy fixes: fee label, first-job copy, date formats, sign-out confirm, hide Task ID | S | |
| 3. Request page D04–D11 | M | |
| 4. Proposals E01–E11 and `MoneyBreakdown` | M | |
| 5. Checkout F01–F05 with Lift to pay | L | needs the production gate decision |
| 6. Task G01–G18 | L | |
| 7. Requirement sheet | M | Martin |
| 8. Completion moment | M | Martin |
| 9. Intake | L | server work for questions |

## G. Capture issues, placed in the plan

| Issue | Cause | Phase |
|---|---|---|
| Intake loses progress on Back | state is in `useState` (`intake/index.tsx:244,252`); no `usePreventRemove`; the draft is created only on submit (`:1160`) | 6: confirm before leaving plus a local draft |
| 15 manual questions | server-driven, with no cap (`manualApi.ts:77`, `manualState.ts:22`) | 6, needs backend work; chat-first intake |
| Updates list under the status bar (B07) | header has no backing | `ScreenShell` in phase 1 |
| Conversation header clips (M03) | header has no backing | `ScreenShell` in phase 1 |
| Near-empty G15, G10, D08 | sections are their own pages | fold into the sheet and `EmptyState`, phases 3 and 5 |
| Home "Your work" card disappears | `readOnFocus=false` on Home; 30 s freshness gate; any invalidation hides it (`useCurrentWork.ts:51-64`, `requests.tsx:244`) | phase 2: keep the last good value and refetch on focus |
| Developer details | Task ID at `task/[id].tsx:610-612`; N11/N12 are gated to the preview channel (`runtime.ts:17`) | phase 2 |
| E06 timestamp | `toLocaleString` at `ChatQuote.tsx:144` | phase 2: use `formatTimestampDate` |
| Sign-out without confirmation | `profile.tsx:147-149` | phase 2 |

## Decisions for Sebastian and Martin

1. **Status-zone colour.** Violet rising light by stage, neutral charcoal, or a hue per stage. *I recommend violet rising light.*
2. **Sheet colour.** Dark `#17191C` everywhere, or white only at payment. *I recommend dark.*
3. **Win effect.** Violet flood with an iridescent edge, edge only, or flood with an icon burst. *I recommend the flood with the edge, and no icons.*
4. **Effect engine.** The WebView WebGL engine (ships over the air), or Skia (new binary). *I recommend WebView.*
5. **Detail anatomy.** Status zone plus sheet, or a single column. *I recommend zone plus sheet.*
6. **Onb-13 orb.** Drop it and keep the chat. *I recommend dropping it.*
7. **First job and insurance.** The copy "No HustleXP platform fee on your first job" needs a server flag, and "Insured" needs a field on the customer types. *I recommend both before checkout work starts.*
8. **Lift to pay production gate.** It stays off, so phase 5 either ships behind it with the tap pill as the default, or waits.

## Proposed implementation phases

Each phase ends in one device build for the founders to score.

1. **Foundations:** tokens, `ScreenShell`, the pills, `FactRow`, `ProgressList`, live reduced motion. Scored on a component gallery page.
2. **Copy and trust fixes:** the section G fixes, fee label, sign-out confirmation, date formats, hiding the Task ID.
3. **Request page:** D04, D05 (requirement sheet), D10, D11.
4. **Proposals:** E01–E11, including the comparison and the open proposal, with `MoneyBreakdown`.
5. **Checkout:** F01–F05 with the spinner-to-check pill, and Lift to pay behind its gate.
6. **Task:** G01–G18, then the completion moment, then intake (Back safety and chat-first).