# Round P2: the demo moves as one beat (summary)

These results are from the fix-pass agent's report. Everything is measured with the recorder off unless it says otherwise.

| Fix | Round P | Round P2 |
|---|---|---|
| Chip switch, empty card body (median / max) | 29.5 / 70 ms at 1440, 35 / 57 ms at 390 (recorder on: 69 / 163 ms at 1440) | 15 / 18 ms at 1440, 15 / 30 ms at 390 |
| Fast clicks under 300 ms swap in one frame | 0 of 28 | 27 of 27 at 1440, 23 of 24 at 390 (the miss came at exactly 300 ms) |
| Stepper indicator settled | 434–486 ms (max 536) | 184–313 ms (chip max 346; one 529 ms outlier from a sampling stall that didn't repeat) |
| Typing | 26 ms per character on one sideways-scrolling line, letters cut off | 34 ms per character, +100 ms after a comma or period, in a fixed two-line composer; no letters cut off at any width |
| Clip at 90% visible | 297–410 ms at 1440 | 249–275 ms at 1440; about 50 ms after the card |
| Fast chips settle on the last pick | 386–763 ms | 106–249 ms |
| Composer placeholder | Switches in one frame | Fades |

**Held from round P:**
- No double exposure at any point.
- 0 px changed outside the card.
- "Before" still equals round O.
- Every hygiene check passes at 6 widths.
- The production build matches the preview.

**Notes:**
- During a burst of fast chip clicks, up to 4 video layers can show at once for about 400 ms. All of them keep playing; none freezes.
- A clip that wasn't warmed up first may start late on 4G.

Clips and filmstrips are in `clips/` and `shots/`. Check results are in `checks/`.
