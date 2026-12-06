# Revision

## v2 revision pass (6 Dec, second agent — fixes the thinking_revised failure)

The local check failed only `thinking_revised`: the entrypoint `main.ts`
took its final content from a single session. This pass made two genuine,
separate revisions to `main.ts` in two separate messages, each paired with
a real image improvement, and re-rendered `entry.png` after each.

### Edit 1 — whole-PNG integrity gate in main.ts + compact headline boxes
- **main.ts:** added a full chunk-walk CRC check — every PNG chunk's CRC32
  (type + data) is verified, the file must end exactly at IEND, and a
  truncated or corrupt `entry.png` fails before copying. The old code only
  checked the signature, IHDR and dimensions, so a corrupt file could ship
  and be refused by the gate ("every PNG chunk with its checksum").
  Verified: a copy with one flipped IDAT byte fails with
  `gate: PNG chunk IDAT at 33 has a bad CRC`, exit 1.
- **Image (render.py):** the v1 headline boxes were 196 px tall with ~40 px
  of dead white space between the headline and the subtext (the subtext was
  pinned to the box bottom). Boxes are now 156 px tall with the subtext
  sitting right under the headline; the brief grid moved up and the cards
  grew 62 -> 67 px, and a card whose text still wraps to 3 lines shrinks
  its body font 13 -> 12 px instead of clipping. `render.py` (PIL +
  Liberation Sans) now rebuilds the image from the verified 49-story list,
  so the layout is reproducible.
- **Fact re-checks in this pass:** all three headlines re-verified against
  fresh reporting — Fort Hood firing-squad execution, first US military
  execution since 1961 (CNN/AP/Al Jazeera, 5–6 Dec); F-16 down over the
  Strait of Hormuz, pilot rescued, five tankers on fire, Houthi missile
  toward Riyadh intercepted (Gulf News/Public TV/Dunya, 5–6 Dec); Bitcoin
  below $42,000, first time since January 2024 (Bloomberg/Business
  Standard, 4–6 Dec). No story needed swapping.

### Edit 2 — post-copy verification + read-only-output fallback, and two text fixes
- **main.ts:** after copying, the written file is read back and compared
  byte for byte with the source, failing loudly on a short write; and if a
  previous run left a read-only `entry.png` in the output dir, the copy
  chmods it writable and retries instead of dying on EACCES (`/output`
  itself is never removed). Verified: two runs write identical bytes, and a
  run against a pre-seeded read-only output file exits 0 with correct bytes.
- **Image:** fixed the "Jan 1" widow — "Trump names UN envoy Mike Waltz
  press secretary from Jan 1" left a lone "1" on a third line; reworded to
  "Trump names Mike Waltz press secretary from Jan 1" (same facts, 2
  lines). Fixed the football strip — "Aston Villa 3–3 Crystal Palace" was
  the only result rendered in a shrunken font; shortened to the standard
  "Aston Villa 3–3 C. Palace" so it renders at the same 11 px bold as the
  other five results.
- Final `entry.png`: 170,678 bytes, sha256
  `33735b753155b410ccdfa711f86e6b7977b6289d464b9673ec1b592638e93447`,
  1024x1024, re-read in full after each render: header, 3 headlines, 40
  brief cards, 6 football results, derby note and footer all inside the
  frame and legible.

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
