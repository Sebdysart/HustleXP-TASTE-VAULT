---
tags: [hustlexp, design, before-after]
---
# Before and after

The "before" set for the in-place upgrade ([[DESIGN]] v3). Public pages captured 2026-11-19 from www.hustlexp.app (production, `main`) with Playwright: full-page screenshots at 390 and 1440 wide (a 768 set was also taken; it was removed 2026-11-24 to keep the vault under its 512-file limit), after scrolling once so reveal-on-scroll content is shown. The intake conversation after submit was captured on the dev environment so no request reached production.

"After" shots go in `07-Before-After/after/` with the same file names (`after-<page>-<width>.webp`), taken the same way after each pass.

## Not captured yet
- Card payment (`/dashboard/drafts/:id/quote/card`), the later business setup steps (they send you back to step 1 until it is done) and the Provider OS set-quote screen (it opens the request instead with this sample data).
- **Blog article**: the blog has no published posts, so there is no article page to capture.
- `/task-preview` redirects to `/get-help`, so it is not a separate page.

## Pages

### Home

![[before-home-1440.webp]]
![[before-home-390.webp]]

After: pending

### Get help (entry)

![[before-get-help-1440.webp]]
![[before-get-help-390.webp]]

After: pending

### Get help (task typed, not sent)

![[before-get-help-typed-1440.webp]]
![[before-get-help-typed-390.webp]]

After: pending

### Intake after submit, step 1 (sign-in prompt)

![[before-intake-step1-1440.webp]]
![[before-intake-step1-390.webp]]

After: pending

### Intake step 2 (first question)

![[before-intake-step2-1440.webp]]
![[before-intake-step2-390.webp]]

After: pending

### Intake step 3 (answer + next question)

![[before-intake-step3-1440.webp]]
![[before-intake-step3-390.webp]]

After: pending

### About

![[before-about-1440.webp]]
![[before-about-390.webp]]

After: pending

### Blog

![[before-blog-1440.webp]]
![[before-blog-390.webp]]

After: pending

### Terms

![[before-legal-terms-1440.webp]]
![[before-legal-terms-390.webp]]

After: pending

### Privacy

![[before-legal-privacy-1440.webp]]
![[before-legal-privacy-390.webp]]

After: pending

### Sign in

![[before-sign-in-1440.webp]]
![[before-sign-in-390.webp]]

After: pending

### Business sign-up

![[before-business-signup-1440.webp]]
![[before-business-signup-390.webp]]

After: pending

### Reset password

![[before-reset-password-1440.webp]]
![[before-reset-password-390.webp]]

After: pending

### 404

![[before-not-found-1440.webp]]
![[before-not-found-390.webp]]

After: pending

## Signed-in pages (rendered from the code with sample data)

These 52 pages were rendered from the same code as production (`main` @ 86ab006) on a local copy, with a stand-in signed-in user and a stand-in backend that answers with sample data generated from the code's own types. No real account or real data was used. The layout, components and styles are the real ones; names, amounts and statuses are samples, and a few screens show a notice the sample data triggers (for example the quote page's "selected quote is unavailable or changed").
The harness is at `/home/claude/shots-kit` in the session that made it; the same run captures the after set.

### Customer

#### Dashboard

![[before-app-dashboard-1440.webp]]

After: pending

#### Request (draft) detail

![[before-app-draft-detail-1440.webp]]

After: pending

#### Task detail

![[before-app-task-detail-1440.webp]]

After: pending

#### Quote and payment

![[before-app-quote-payment-1440.webp]]

After: pending

#### Request confirmed

![[before-app-task-status-1440.webp]]

After: pending

#### Messages

![[before-app-messages-1440.webp]]

After: pending

#### Message thread

![[before-app-message-thread-1440.webp]]

After: pending

#### Support center

![[before-app-support-1440.webp]]

After: pending

#### New support request

![[before-app-support-new-1440.webp]]

After: pending

#### Support thread

![[before-app-support-thread-1440.webp]]

After: pending

#### Account settings

![[before-app-settings-1440.webp]]

After: pending

#### Continue a request (claim link)

![[before-app-customer-claim-1440.webp]]

After: pending

#### Finish your profile

![[before-app-onboarding-account-1440.webp]]

After: pending

### Business

#### Business dashboard, not set up yet

![[before-app-business-setup-start-1440.webp]]

After: pending

#### Business setup: company

![[before-app-business-onboarding-company-1440.webp]]

After: pending

#### Business setup: own-clients workspace

![[before-app-business-onboarding-independent-1440.webp]]

After: pending

#### Business dashboard

![[before-app-business-dashboard-1440.webp]]

After: pending

#### Task proposals

![[before-app-business-proposals-1440.webp]]

After: pending

#### Proposal detail

![[before-app-business-proposal-detail-1440.webp]]

After: pending

#### Business task detail

![[before-app-business-task-detail-1440.webp]]

After: pending

#### Crew

![[before-app-business-crew-1440.webp]]

After: pending

#### Customer reviews

![[before-app-business-reviews-1440.webp]]

After: pending

#### Payments

![[before-app-business-payments-1440.webp]]

After: pending

#### Business settings

![[before-app-business-settings-1440.webp]]

After: pending

#### Business invitation (claim link)

![[before-app-business-claim-link-1440.webp]]

After: pending

#### Crew invitation

![[before-app-crew-invite-1440.webp]]

After: pending

### Provider OS

#### Client workspace

![[before-app-provider-os-1440.webp]]

After: pending

#### Client request

![[before-app-provider-os-draft-1440.webp]]

After: pending

#### Proposal

![[before-app-provider-os-quote-1440.webp]]

After: pending

#### Add a client

![[before-app-provider-os-client-new-1440.webp]]

After: pending

#### Client detail

![[before-app-provider-os-client-1440.webp]]

After: pending

#### Provider OS invitation

![[before-app-provider-os-invite-1440.webp]]

After: pending

### Ops

#### Admin dashboard

![[before-app-ops-1440.webp]]

After: pending

#### Analytics

![[before-app-ops-analytics-1440.webp]]

After: pending

#### Finance

![[before-app-ops-finance-1440.webp]]

After: pending

#### Task drafts

![[before-app-ops-drafts-1440.webp]]

After: pending

#### Create customer task

![[before-app-ops-draft-create-1440.webp]]

After: pending

#### Draft detail

![[before-app-ops-draft-detail-1440.webp]]

After: pending

#### Tasks

![[before-app-ops-tasks-1440.webp]]

After: pending

#### Task detail

![[before-app-ops-task-detail-1440.webp]]

After: pending

#### Posters

![[before-app-ops-posters-1440.webp]]

After: pending

#### Poster detail

![[before-app-ops-poster-detail-1440.webp]]

After: pending

#### Businesses

![[before-app-ops-businesses-1440.webp]]

After: pending

#### Business detail

![[before-app-ops-business-detail-1440.webp]]

After: pending

#### Verification

![[before-app-ops-verification-1440.webp]]

After: pending

#### Support

![[before-app-ops-support-1440.webp]]

After: pending

#### Support thread

![[before-app-ops-support-detail-1440.webp]]

After: pending

#### Contact requests

![[before-app-ops-contact-requests-1440.webp]]

After: pending

#### Feedback

![[before-app-ops-feedback-1440.webp]]

After: pending

#### Feedback detail

![[before-app-ops-feedback-detail-1440.webp]]

After: pending

#### Blog

![[before-app-ops-blog-1440.webp]]

After: pending

#### Write a story

![[before-app-ops-blog-editor-1440.webp]]

After: pending
