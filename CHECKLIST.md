# Pre-submit checklist — news-image-20261206

- [x] Brief read first: competition.yaml + RULES.txt (pairwise image judge, density wins, 50 paid places, $100).
- [x] 49 verified stories, all checked against reports published 6 Dec 2026 (3 headlines + 40 briefs + 6 football results).
- [x] entry.png 1024x1024, 170,678 bytes (< 1 MiB), sha256 33735b753155b410ccdfa711f86e6b7977b6289d464b9673ec1b592638e93447 (v3, after the v2 revision pass).
- [x] main.ts written from scratch (not the kit starter); copies entry.png to /output/entry.png, validates gate limits, no network.
- [x] Determinism: ran main.ts twice into two dirs — identical sha256 both runs and matches entry.png.
- [x] v2 revision pass (second agent, fixes thinking_revised): two separate genuine edits to main.ts in two separate messages — (1) whole-PNG chunk/CRC validation, (2) post-copy byte verification + read-only-output chmod fallback. Paired image fixes: compact headline boxes (dead space removed), taller brief cards with per-card adaptive font, Waltz "Jan 1" widow fixed, "Aston Villa 3–3 C. Palace" at full size. All three headlines re-verified against fresh 5–6 Dec reporting. render.py rebuilds entry.png deterministically from the verified 49-story list.
- [x] CRC gate verified: corrupted copy fails with `gate: PNG chunk IDAT at 33 has a bad CRC`, exit 1. Read-only stale output: run exits 0 with correct bytes.
- [x] README has 3 live badges with slug news-image-20261206 + Janetide/news-image-1206 in every URL; rank/reward badges wrapped in links to the bounty page.
- [x] index.html written from scratch; LICENSE (MIT) present; REVISION.md documents the sports-strip fix.
- [x] No previous competition's build files were read.
- [ ] NOT done by this builder: repo creation (Janetide/news-image-1206), push, About, submit — parent to do.
