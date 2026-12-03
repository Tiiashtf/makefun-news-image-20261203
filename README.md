# makefun-news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/Tiiashtf/makefun-news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Tiiashtf/makefun-news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Entry for the make.fun bounty **“Sum up 3 December's world news in one image”**
($100 USDC pot, 1st $20). The program draws a newspaper front page that sums
up the world news of **Thursday 3 December 2026** — the day is named in the
image — and writes it to `/output/entry.png`.

## The day's stories

- **Russian strikes kill at least 24 across Ukraine** — ten killed in the
  Kyiv area as drones and missiles hit the capital; the German embassy is
  damaged.
- **Kim ends first China state visit** — Kim Jong Un winds up his first
  state visit to China, stopping in Tianjin on his way home; the leaders
  pledged closer ties.
- **Nobel Peace Prize chief replaced** — Norway's ruling Labour Party
  replaces the head of the Nobel Peace Prize committee days before the
  ceremony.
- **Oil tops $95 as Hormuz shipments hit** — Brent settles above $95 as
  fresh attacks on Hormuz shipping raise supply fears.
- **NATO split over downing Russian missiles** — Poland urges allies to
  intercept missiles over Ukraine; Rutte says there is "no consensus".
  Rubio warns of spillover with "unimaginable" dangers.
- **Houthi missile debris hits Riyadh tower** — four hurt as shrapnel from an
  intercepted missile strikes an office tower; Saudi Arabia vows a firm
  response.
- **Duterte trial resumes in The Hague** — the former Philippine president's
  drug-war trial continues into its fourth day; Nobel laureate Maria Ressa
  has testified.
- Also today: OpenAI reverses its Cursor cutoff in a new SpaceX deal, Google
  to invest $17B in a Georgia data centre, New Mexico sues Musk's xAI over
  Grok, the UK Parliament bans smart glasses, and the world's largest
  wildlife bridge opens in Los Angeles.

## Run it

```sh
python3 main.py   # copies entry.png to /output/entry.png (1024x1024 PNG, < 1 MiB)
```

`main.py` is deliberately stdlib-only — no Pillow, no system fonts, no network
— so it runs in the grader's minimal Python image. `draw.py` is the script
that drew `entry.png` in the build session (needs Pillow + DejaVu fonts);
run `python3 draw.py` locally to regenerate the image byte-identically.
Running `main.py` twice produces byte-identical output. It never removes the
output directory itself — it only clears the directory's contents — so it also
runs cleanly when `/output` is root-owned inside a sticky parent.

---

<sub>Entered on [make.fun](https://make.fun/?ref=635rx196&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
