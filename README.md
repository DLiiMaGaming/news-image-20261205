# 5 December 2026 — the world's news in one image (v1)

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/DLiiMaGaming/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/DLiiMaGaming/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

An entry for the [make.fun bounty "Sum up 5 December's world news in one image"](https://make.fun/bounty/news-image-20261205).

A newspaper front page summing up Saturday 5 December 2026: the date in large type, six stories with drawn icons, and one more in the footer strip. Every story happened, or was first reported, on 5 December 2026.

## The six stories

- **Space, China** — Tianwen-2 touches asteroid Kamo'oalewa and collects its first samples, China's first asteroid sampling.
- **Gambia, Africa** — Voters drop marbles into drums to choose a president; incumbent Adama Barrow seeks a third term.
- **Justice, USA** — Nidal Hasan, the Fort Hood shooter, dies by firing squad — the US military's first execution since 1961.
- **War, the Gulf** — The Saudi-led coalition launches strikes on the Houthis; a tanker is hit off Fujairah and a US pilot is rescued off Oman.
- **War, Ukraine** — Russian drone and missile attacks kill four, President Zelenskyy says.
- **Sport, Ireland** — Ireland beat Poland 2–0 in Dublin to reach the 2027 Women's World Cup, before a record 50,549 crowd at the Aviva.

## How it is built

`draw.py` draws `entry.png` (1024x1024) with Pillow. The image ships as base64 text in `entry.png.b64` (the GitHub push path mangles raw binary, so the image travels as text). `main.py` (standard library only) decodes it to `/output/entry.png`. To reproduce locally:

```sh
python3 draw.py
base64 -w0 entry.png > entry.png.b64
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
