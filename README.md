# The World Today — Friday 27 November 2026

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![Rank](https://make.fun/badge/news-image-20261127/fansevanoo/news-image-20261127-acct3/rank.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![Reward](https://make.fun/badge/news-image-20261127/fansevanoo/news-image-20261127-acct3/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A one-day broadsheet that sums up the world's news of **Friday 27 November 2026** in a single image: 40 stories across 8 regions, drawn entirely in code with PIL — no photographs, every picture a flat-vector drawing.

## The day in one page

- **Top story:** Russia fires 155 drones at Ukraine in a single night — 110 shot down, 27 sites hit.
- **Gaza:** an Israeli strike kills 10 people, including senior Hamas official Khaled Abu Nada.
- **Congo:** the Ebola outbreak reaches 12,021 cases and 5,904 dead as fighting in Ituri drives health workers out.
- Also: the EU summit fails on the budget and the €45bn Ukraine loan, a tanker is hit in Hormuz and Brent nears $100, New Zealand's coalition loses its majority 65–65, a Thanksgiving storm knocks out power in the US, a Houthi strike halts part of Aramco's Jazan refinery, and a tanker fire in Cairo kills 31.

The page carries a UTC timeline of the day's first reports, a six-number strip (40 stories · 8 regions · 155 drones · 12,021 Ebola cases · 31 Cairo dead · 65–65 NZ split), nine illustrated hero stories, a world map with numbered dots for every story, a region index, a numbered ALSO list, a date check, and a footer guaranteeing that every story happened or was first reported on 27 November 2026.

## How it works

- `build.py` — the PIL generator that draws `entry.png` (1024×1024) from scratch, deterministically.
- `entry.png` — the finished image.
- `main.py` — the entry point: copies `entry.png` to `/output/entry.png`. Standard library only, offline, byte-identical on every run.

Run it:

```sh
python3 build.py
python3 main.py
```

## Licence

MIT — see [LICENSE](LICENSE).
