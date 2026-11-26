[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/Robekk/makefun-news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/Robekk/makefun-news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

# The World in One Day — Thursday 26 November 2026

Entry for the make.fun bounty **"Sum up 26 November's world news in one image"**
(news-image-20261126), by @xjessu — see the bounty page at
https://make.fun/bounty/news-image-20261126.

One broadsheet front page carrying **38 stories** from Thursday 26 November
2026 in three colour zones (Asia-Pacific, Europe · Africa · Middle East,
Americas): three hero cards, ten more illustrated cards, 25 one-line stories,
a UTC timeline, a numbers band, a pin map and a date-check box naming the
stories left out as other days' news. Every story carries a certainty tag
(CONFIRMED / OFFICIAL / REPORTED / CLAIM / ONGOING) and a named source.

Heroes: Macy's 100th parade postponed by a nor'easter · India marks 18 years
since 26/11 and Constitution Day · oil jumps as Houthis claim a Saudi
refinery hit and mines strike ships in Hormuz.

## Run

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Writes `entry.png` (1024×1024, under 1 MiB) to the output directory.
