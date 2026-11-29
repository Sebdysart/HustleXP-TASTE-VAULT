---
tags: [hustlexp, design, surfaces, provider-os]
---
# Provider OS

Pages today [repo]: `ProviderOsDashboard`, `ProviderOsClientDetail`, `ProviderOsClientNew`, `ProviderOsInviteAccept`; CRM: `ClientsDirectory`, `ClientForm`, `MarketplaceOptInCallout`. Business side: `BusinessDashboard`, `BusinessTaskDetail` (dark command center), `BusinessProposals`, `BusinessPayments`, `BusinessReviews`, `BusinessSettings`.

## Direction (from product decisions)
- One business account, one dashboard: HustleXP marketplace tasks/proposals **and** the provider's own off-platform jobs live side by side.
- Free tier directly accessible; premium adds features. No "request access" gate in the UI.
- Customer and provider act on the same job record (accept quote, scope, status).

## Feel  [proposed]
A tool a contractor opens 20 times a day. Fast, dense, quiet. Closer to a good field-service or ops tool than to the marketing site.
- Dark like the rest of the product today (cards and borders per [[Cards and Tiles]]; page background Martin's call). Violet only for the main action.
- Left rail on desktop (Jobs · Clients · Quotes · Payments · Reviews · Settings), bottom tab bar on mobile.
- **Jobs list** is home: one list, source tag on each row (`HustleXP` vs `Own job`), status pill, date, client, amount. Filter chips by status.
- **Job record**: same anatomy as the customer's record card, plus provider-only notes. Timeline down the right side on desktop.
- **Clients**: table on desktop, cards on mobile. Invite link is a primary action on the empty state.
- Tier/XP shows in the account header and a progress strip, nowhere else.
- Premium features appear as normal features with a small "Premium" label, not as locked grey boxes.

## Empty states  [proposed]
- No jobs: "Add your first job or share your invite link." Two buttons.
- No clients: invite link with copy button front and centre.

Related: [[Cards and Tiles]] · [[Status and Tiers]] · [[Ops Console]]
