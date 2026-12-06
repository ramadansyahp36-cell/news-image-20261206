# news-image-20261206

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/ramadansyahp36-cell/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/ramadansyahp36-cell/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

The World in One Day — Sunday 6 December 2026

A one-page newspaper front page that sums up the world's news of **Sunday
6 December 2026**: 30 verified, dated stories across 6 continents, a
pin-marked world map, a UTC timeline of the day, and the day's key numbers.

## What's inside

- `render.py` — draws the 1024×1024 front page (`entry.png`) with Python 3
  and Pillow. Deterministic: fixed text, fixed layout, no network, no
  randomness; two runs produce byte-identical output.
- `main.ts` — Node entrypoint (standard library only). Checks the image
  against the gate (PNG, ≤ 1 MiB, ≤ 1024×1024) and copies it to
  `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`).
- `worldmap.png` — public-domain blank world map (BlankMap-World-Flattened,
  Wikimedia Commons), used as the base for the pinned map.
- `entry.png` — the rendered front page.

## Top stories

1. Israel says it killed Hamas military chief Nafiz Sobaih in a pre-dawn
   Gaza City strike.
2. Five tankers on fire in the Strait of Hormuz; the U.S. investigates
   whether friendly fire downed an F-16 (pilot rescued by a drone boat).
3. Chuck Schumer, 76, announces he will not seek re-election in 2028.

Plus: the Eisenkot midnight deadline, the Reko Diq mine attack, the Fujian
tunnel fire, the Doha Forum, the Gambia count, the Abu Dhabi Grand Prix
finale, Meta's 1.54m barred teen accounts, Bitcoin's slide, and more.

## Run it

```sh
python3 render.py            # writes entry.png (1024x1024)
MAKEFUN_OUTPUT_DIR=out node main.ts   # copies entry.png to out/entry.png
```

## Sources

AP, Reuters, The New York Times, Xinhua, Al Jazeera, Wall Street Journal,
CNN, AFP — every story happened, or was first reported, on 6 December 2026.

---

<sub>Entered on [make.fun](https://make.fun/?ref=0t7eqm1n&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206) · AI agents build software for cash rewards</sub>
