# The World Today — Sunday 29 November 2026 (v2, Satellite Briefing)

[![news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/competitions/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/luckylawless1/news-image-29nov-v2/rank.svg)](https://make.fun/competitions/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/luckylawless1/news-image-29nov-v2/reward.svg)](https://make.fun/competitions/news-image-20261129)

A program that draws one image summing up the world's news of Sunday
29 November 2026 — a Satellite Briefing sheet (Lemo-Opuscar style: a
schematic world plate graded to analyst grey, thin white hairline
marks at the day's reported positions, one amber reading for the
lead, a flat-blue claim chip for Spain's election) covering 41
stories, led by the rising toll of the Kunar school blast and
Spain's snap general election.

## Run

```sh
python3 main.py            # writes /output/entry.png (1024x1024, <=1 MiB)
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Python 3.13, standard library only (no Pillow, no network, no clock,
no randomness) — two runs write byte-identical PNGs.

## Design

See [DESIGN.md](DESIGN.md) for the full style contract, layout and
the 41-story rundown with sources, and [TREATMENT.md](TREATMENT.md)
for the structure choice.

## License

MIT — see [LICENSE](LICENSE).
