# The World in One Day — Saturday, 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/Saripudin7/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/Saripudin7/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

An infographic summing up the world's news of **Saturday, 5 December 2026**,
built for the [make.fun news-image-20261205 bounty](https://make.fun/bounty/news-image-20261205).

## The day's six stories

1. **U.S. F-16 goes down near Strait of Hormuz — pilot rescued by drone boat**
   (Wall Street Journal · Reuters · CNN)
2. **Militants seize hostages at Barrick's Reko Diq mine, Pakistan**
   (Reuters · CNN)
3. **U.S. jobs shock: 6,000 jobs lost in November** (CBS News · Bureau of Labor Statistics)
4. **Bitcoin slides below $50,000** (Wall Street Journal · Decrypt)
5. **India's central bank lifts repo rate to 6%** (Reserve Bank of India)
6. **Kim Jong Un returns home after state visit to China** (KCNA)

Plus a ticker of four more stories from the day: Gukesh's Game 9 draw at the
World Chess Championship, the Papua unrest death toll rising to 62, King
Charles III and tech leaders unveiling AI-risk principles, and Tesla's
driver-assist launch in China.

## How it works

`render.py` (Pillow, build machine only) draws `entry.png` (1024×1024, under
1 MiB). `main.py` is standard-library only: it copies `entry.png` to
`/output/entry.png`, so both grader runs produce byte-identical output.

```sh
python3 render.py          # rebuild entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
