# Round J system: round I with the blind judge's gaps closed (judge-i/verdict.md)

Source: `/home/claude/north-star/work-full-j/` (`src.html`, `style.css`, `demo.js`, `build.py`; checks `cap.py`, `playj.py`, `collide.py`, `contrast.py`, `a11y.py`, `capm.py`, `vcheck.py`, `tgt.py`, `weight.py`; the judge's capture as `judge_capture.py` into `work-full-j/judge/`, side-by-sides round I | round J | the judge's top reference in `work-full-j/side/side-*.webp`). Everything not listed is round I's.

## Hero: one composed object
- Stage 760 (680 at 1200-1399, 640 at 1200-1279, 760 centred at 960-1199): the clip 560 x 640 on the right in a 6 px violet frame (the violet slab is gone); ONE card, 400 x 492, overlapping the clip's lower-left and hanging 100 below it, inside the section. "Example: businesses and prices are illustrative." + Replay/Pause sit under the clip beside the card.
- The card is the demo. Chat state: head (HustleXP, Example), the conversation, the composer. Then: the chat fades (200 ms), folds into the request row pinned at the top (grid rows 1fr to 0fr, 420 ms), the quote slides in under it (320 ms), "Quote reviewed" lands as a lit tag beside "Insured", then "Choose this quote" presses to "Quote chosen". The quote state is the resting state (no-JS, reduced motion, ?poster, phones); total $193.50 at 48 Archivo.
- Removed from the hero: the separate quote sheet, the "Behind the scenes" beats, the request-filling rows, the lifecycle bar in the chat, the phone's in-chat quote card.
- Phone (<960): the same object stacked (clip 220 tall, the card 474 overlapping its lower-left by 64), one chip row that scrolls sideways with a mask fade at its edges, the offer line kept, the area line only in the footer. Input stays one pill from 375. Hero ends at 1139 (was 1625).

## Sections
- **Nextdoor:** left column = "29" (232 Archivo) over "recommendations on Nextdoor" (48), the neighborhoods, then the HustleXP business row once with "Recommended on Nextdoor" (still `NEXTDOOR_URL`). Right: Julie's post; Dennis's two posts as one thread card (19 Jun, 2 Jul). Tags once per card as quiet 13 px text. Phone: snap carousel, cards min(300, 100% - 48) with the next one peeking; it takes keyboard focus only while it scrolls.
- **Services:** cards 248 tall; every figure 270 px box (about 214 visible), centre 120 from the card's right edge, feet cut by the same 14.75%; light from above = 1 px top highlight on the card + 1 px top rim on each figure (no glow). Phone: 2 x 3 tiles, 96 figures, one-line names.
- **How it works:** two surfaces (step card #141119, UI card #2A2434) and the one lift shadow; no inset band. Numerals 48 Archivo in lit violet. Step 2's quote centred. Step 3's panel filled with Appointment set / Work started / Proof photos sent. Phone: no card in a card (steps on the canvas, numeral beside the title, UI card only), the events list hidden; 1846 tall (was 2079).
- **People band:** wash clip full container width, 640 tall (the whole figure shows); paint inset 320 x 400 inside the frame, 32 from its bottom-right; proof chip above the inset, off both subjects. Phone and tablet: no inset.
- **Trust:** the photo bleeds to the panel edge; chip sublines 13.
- **Business:** flat violet; the lower-left holds three steps (beside the request card at 1400+, under the button at 960-1399, titles only on phones).
- **FAQ:** support card body 16 `--ink-muted`, title 20.

## New strings (not in the deck)
- Nextdoor: "From neighbors in Union Hill and Tam O Shanter West, on HustleXP’s Nextdoor business page." (replaces "What neighbors wrote on HustleXP’s Nextdoor business page."), "2 posts", "Recommendations" (list name). Neighborhood spelled as Nextdoor shows it ("Tam O Shanter West", no apostrophe).
- Hero: "Example: a request to HustleXP and the quote it gets" (card name), "Example quote" (group name), "Quote reviewed" (tag), live-region lines "Example quote from a … before tax.", "Quote reviewed by HustleXP."
- How it works step 3: "Appointment set", "Work started", "Proof photos sent", "1 photo".
- Business steps (derived from the deck's business line): "Get a scoped request" / "HustleXP asks the follow-up questions, so the details arrive with the job."; "Send your quote" / "HustleXP reviews it before the customer sees it."; "Take payment at checkout" / "The customer approves and pays; payment goes to your payment account."; list name "How it works for a business".
