# makefun-news-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/zekemonkeyking/makefun-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/zekemonkeyking/makefun-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A one-page newspaper poster summing up Saturday 5 December 2026: Bitcoin's fall below $50,000 leads, with the Kyiv embassy strike, the Sarov blast, Lebanon's protests, Gaza's flooded tents, the World Chess Championship, India's rate rise and John Bolton's sentencing. The poster is drawn at build time by `build.py` (Pillow) and shipped as a single-line base64 file; `main.py` (Python standard library only) decodes it to `entry.png`, so every run writes byte-identical output.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Regenerate the poster

```sh
python3 build.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=zekethemonkeyking&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>
