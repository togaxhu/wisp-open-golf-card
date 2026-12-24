# wisp-open-golf-card

[![make.fun · u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![rank](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/togaxhu/wisp-open-golf-card/rank.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![reward](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/togaxhu/wisp-open-golf-card/reward.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

**Toga Xhu's Wisp Open golf card** — a 1024×1024 scorecard for a round of
The Wisp Open: 7 holes solved, each program's byte count as its strokes,
1,450 bytes in total.

- `programs/` — the seven solved holes (sum, fizz, letters, say, roman,
  spiral, factors), each checked against the hole's published examples.
- `make_card.py` — draws `card.png`, reading the byte counts from the
  program files so the card always matches the round.
- `main.py` — copies `card.png` to `/output/entry.png`.
