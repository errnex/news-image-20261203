# The World in One Day — Thursday 3 December 2026: 42 stories, 7 regions

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/competitions/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/errnex/news-image-20261203/rank.svg)](https://make.fun/competitions/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/errnex/news-image-20261203/reward.svg)](https://make.fun/competitions/news-image-20261203)

One image summing up the world's news of Thursday 3 December 2026: 42 stories
across 7 regions, with a real world map and numbered pins, a UTC timeline,
a day-in-numbers strip, per-story OFFICIAL / CONFIRMED / REPORTED badges, and
a DATE CHECK box naming the near-miss stories that happened on other days.

## The day

- **Kyiv:** a Russian strike hits a shopping centre, 4 killed, on a third straight day of raids.
- **Markets:** Bitcoin crashes about 14% to a two-year low; the whole crypto market falls below $2 trillion.
- **Washington:** Nvidia chief Jensen Huang testifies to the Senate on AI chips reaching China; Trump says rates should fall after a call with Fed Chair Warsh.
- **Gaza:** the US-led stabilisation force says up to 500 troops could deploy within 60 days.
- **Jerusalem:** Eisenkot moves closer to ousting Netanyahu after a party mutiny.
- **Kathmandu:** Nepal declares 3,915 people missing since the August floods legally dead.

The full numbered list of all 42 stories is in the image itself
(`entry.png`), together with the map, the UTC timeline and the date check.

## How to run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` (Node 22, standard library only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output/entry.png`). The image was
drawn programmatically by `render.py` (Python + PIL + DejaVu fonts, world
map from Natural Earth country outlines) and is deterministic: running the
program twice writes the same bytes.

## Sources

Every story was first reported on Thursday 3 December 2026 (UTC): Reuters,
AP, BBC, CNN, WSJ, Al Jazeera, SCMP and Just Security. The DATE CHECK box in
the image lists stories a careless reader would include that happened on
other days (Spotify Wrapped, 2 Dec; the Epstein bill II Senate vote, 2 Dec;
the NSA encryption warning, 2 Dec; the Nvidia +31% rally, 23 Nov; COP31
ending, 22 Nov; Premier League results, played 2 Dec).

## Licence

MIT — see [LICENSE](LICENSE).
