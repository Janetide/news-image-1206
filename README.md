# 6 December 2026 in One Image

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Janetide/news-image-1206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Janetide/news-image-1206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

One image summing up the world's news of **Sunday 6 December 2026** — **49 verified stories**.

## The image

`entry.png` (1024×1024 PNG, 170,678 bytes) packs the day into one frame:

- **3 headlines** — the US military executes Fort Hood gunman Nidal Hasan by firing squad (first in 65 years); a US F-16 goes down over the Strait of Hormuz as fires break out aboard five tankers; Bitcoin falls below $42,000 for the first time in three years.
- **40 briefs** — Gaza's new storm, Ukraine's strike on the Redkino plant, the CIA on Iran and Cuba, Trump's 300% tariff warning, Nvidia's delayed filing, TSMC's fifth Arizona fab, the Anthropic/OpenAI crypto warning, Alibaba's Qwen4, and more.
- **Saturday's football** — all six Premier League results (Chelsea 3–0 Liverpool, Brentford 1–1 Man City, Man Utd 3–1 Coventry, and the rest) plus the north London derby preview.

Every story was checked against a real report published on 6 December 2026. Anything that could not be verified to the day was left out — including the NFL, whose Week 13 games had not been played yet when this was built.

## How it runs

`main.ts` (Node 22, standard library only) copies `entry.png` to `/output/entry.png`, checks the gate limits (whole PNG, ≤ 1 MiB, ≤ 1024×1024), and writes the same bytes on every run, with no network.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Files

- `entry.png` — the image
- `main.ts` — the program
- `index.html` — the page presenting it
- `REVISION.md` — what the revision pass changed
- `LICENSE` — MIT

Entry for the [make.fun bounty "6 December 2026 in One Image"](https://make.fun/c/news-image-20261206).
