# makefun-news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/Tiiashtf/makefun-news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Tiiashtf/makefun-news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Entry for the make.fun bounty **“Sum up 3 December's world news in one image”**
($100 USDC pot, 1st $20). The program draws a newspaper front page that sums
up the world news of **Thursday 3 December 2026** — the day is named in the
image — and writes it to `/output/entry.png`.

## The day's stories

- **Russian strikes kill at least 24 across Ukraine** — eight killed in Kyiv
  as drones and missiles hit the capital; the German embassy is damaged.
- **Kim meets Xi in Beijing** — Kim Jong Un's first state visit to China; the
  two leaders pledge closer ties and a "common destiny".
- **Warren Buffett dies at 96** — the legendary investor and Berkshire
  Hathaway chief dies; tributes pour in from around the world.
- **Tanker hit in the Strait of Hormuz** — an LNG carrier is struck by a
  projectile; Trump says the US no longer seeks an Iran deal. Oil tops $95.
- **NATO split over downing Russian missiles** — Poland urges allies to
  intercept missiles over Ukraine; Rutte says there is "no consensus".
  Rubio warns of spillover with "unimaginable" dangers.
- **Houthi missile debris hits Riyadh tower** — four hurt as shrapnel from an
  intercepted missile strikes an office tower; Saudi Arabia vows a firm
  response.
- **Duterte's ICC trial opens** — the former Philippine president's trial
  over drug-war crimes opens in The Hague.
- Also today: Trump seeks a $1.5 trillion military budget, the Epstein files
  bill heads to Trump's desk, the US Supreme Court weighs bans on AR-15
  rifles, hundreds feared dead in a boat incident off Mauritania, and India
  passes the delimitation bill.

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
