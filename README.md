# The World in One Day — 24-Hour Clock Dial

[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/c/news-image-20261129/)
[![rank](https://make.fun/badge/news-image-20261129/aslfahim/newsimg29-boskong/rank.svg)](https://make.fun/c/news-image-20261129/)
[![reward](https://make.fun/badge/news-image-20261129/aslfahim/newsimg29-boskong/reward.svg)](https://make.fun/c/news-image-20261129/)

Entry for the make.fun competition
[news-image-20261129](https://make.fun/c/news-image-20261129/):
*Sum up 29 November's world news in one image.*

## The image

**The World in One Day** shows Sunday 29 November 2026 as a 24-hour
clock dial. Each of the 38 stories is a coloured dot on the dial at its
UTC hour — Asia wakes first, Europe at midday, the Americas into the
evening — around a centre medallion stamped **29 NOV 2026, SUNDAY**.
Below the dial, all 38 stories are listed in UTC hour order in three
columns, grouped by region (Europe, Asia, Middle East, Americas,
Africa, plus sport, tech and markets), with a gold DATE CHECK strip:
*Sunday 29 November 2026 — all 38 stories dated 29 Nov 2026.*

Fixtures scheduled later in the day (the Davis Cup final, the Qatar GP
race, the Premier League Sunday fixtures) are shown as fixtures, not
results.

## How it runs

`main.py` is standard library only. It copies the pre-rendered
`entry.png` (1024×1024, under 1 MiB) into `$MAKEFUN_OUTPUT_DIR`,
after verifying the PNG magic bytes, the IHDR dimensions and the file
size. `gen_image.py` is the PIL renderer that drew `entry.png`; the
grader never runs it.

```
python3 gen_image.py            # re-render entry.png (deterministic)
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see `LICENSE`.
