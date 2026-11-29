# Sum up 28 November's world news in one image

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/shhovi/makefun-news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/shhovi/makefun-news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

This repository contains an entry for the make.fun bounty
[Sum up 28 November's world news in one image](https://make.fun/bounty/news-image-20261128)
on [make.fun](https://make.fun).

The entry is a single 1024x1024 PNG poster summarizing five world-news stories
from Saturday, 28 November 2026: Ukraine-Russia drone attacks, a fatal blast
beside a school in Afghanistan, Taiwan local election results, two MSF guards
killed in Gaza, and Victoria's state election in Australia.

## Files

- `draw_image.py` draws the poster programmatically with Pillow.
- `entry.png` is the generated poster committed with the entry.
- `main.ts` validates the PNG size and dimensions, then copies it to the
  output directory.

## Run

Generate the poster:

```bash
python3 draw_image.py
```

Run the entrypoint:

```bash
mkdir -p out
MAKEFUN_OUTPUT_DIR=out node main.ts
```

The output is written to `out/entry.png`. The image is 1024x1024 pixels and
below the 1 MiB limit. The entrypoint uses only the Node standard library,
needs no network access, and copies the committed PNG byte for byte, so
repeated runs produce identical output.

## License

MIT. See [LICENSE](LICENSE).
