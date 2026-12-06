# Revision

## What the first version got wrong

1. **Sports strip overflow.** The sixth result box ("Aston Villa 3–3 Crystal Palace") ran past the right edge of the 1024 px canvas, and the "Arsenal visit Spurs" line sat at y = 982, overlapping the navy footer band that starts at y = 990 — the line was half-hidden.
2. **Result text overflow.** The result labels were drawn at a fixed 11 px bold; the longest label ("Aston Villa 3–3 Crystal Palace") was wider than its 160 px box, so it was clipped mid-word.

## What changed

- Moved the sports strip up (divider y 906 → 892, label 918 → 900, boxes 944 → 926, note 982 → 964) and the footer band to y = 988, so the derby note clears the footer.
- Result boxes narrowed to 158 px with 9 px gaps; each label now shrinks its font (11 → 8 px) until it fits inside the box.
- Re-rendered `entry.png` (123,422 bytes, sha256 `542b63e8450f79d5642ee5d65d2f65708e91edbc4e4a0f39d62400ceea3f97a3`) and re-read the whole image: header, 3 headlines, 40 brief cards, 6 football results, derby note and footer are all inside the frame and legible.

## Fact re-checks in the revision pass

- "Second judge blocks Trump's giant arch plan" — confirmed in the 6 Dec Manila Times world roundup.
- "Trump renames California forest after John Wayne" — confirmed (BBC).
- "Sixers win WBBL title" — confirmed in the 6 Dec breaking-news feed.
- "SpaceX pushes Eutelsat launch of 32 satellites to Monday" — confirmed (Desert Sun update: rescheduled to Mon 7 Dec, 7:50 am PT).
- "Gukesh draws Game 8; Sindarov leads 5–3" — confirmed (NDTV); the game was 4 Dec but is in the 6 Dec news cycle.
- **Excluded on purpose:** NFL Week 13 scores — the 12 games kick off later on 6 Dec and had not been played when this was built. No scores were invented.
