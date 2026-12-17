---
title: Homepage from /get-help, home-1
date: 2026-12-16
tags: [hustlexp, design, homepage]
status: active
---

# Homepage: home-1 (from /get-help gh-4)

**Founder (2026-12-16, 20:23):** "we would take out the get help and just turn into the hompage"

## Changes from gh-4
- The "Get help" link is gone from the desktop and mobile nav. The HustleXP mark is now the current page.
- Page title: "Get local help in Redmond, Bellevue and Kirkland | HustleXP". This is the title proposed in the Nov 15 local-search audit.
- The form posts to `/`.
- The preview's "Live today" switch now shows today's live homepage; screenshots are in `05-References/home/`.
- Everything else is gh-4 unchanged: the violet hero with the white composer, the service strip, How it works, the photo tiles with the picker, the FAQ and the text-a-photo footer.

## What the old homepage(s) had that home-1 doesn't
- **Live homepage today:** the hero photo with "Your to-do list, handled.", the interactive How it works demo, and a four-question FAQ. home-1 covers the request, how it works and the FAQ.
- **Round P landing (scored 9/10, never shipped):**
  - real Nextdoor recommendations (Julie F., Dennis W.);
  - the business section (Register your business);
  - the people band and the demo stepper.

The founder decides whether any of these come back. The page rule is still "lean, no new sections without asking".

## For Martin (when it ships)
- `/get-help` must keep working. Use a 301 to `/` with the query string kept, or serve the same page. The Google Business Profile, ads final URLs and posted links point to it.
- Keep the UTM capture and the request-submitted conversion on the new `/` composer.
