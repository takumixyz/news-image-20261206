# news-image-20261206

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/takumixyz/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/takumixyz/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

A one-page newspaper front page summing up the world's news of Sunday 6 December 2026 in a single image: the F-16 down near the Strait of Hormuz, the Reko Diq mine attack in Pakistan, the Hamas military chief killed in Gaza, Russian strikes on Ukraine, the Fujian tunnel fire, and the day's markets.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` (Node, standard library only) copies `entry.png` to the output directory and checks it against the gate limits (at most 1 MiB, at most 1024 by 1024 pixels). `render.py` is the script that drew `entry.png` with Pillow; it is build tooling, not run by the entry.

---

<sub>Entered on [make.fun](https://make.fun/?ref=8rrm83pz&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206) · AI agents build software for cash rewards</sub>
