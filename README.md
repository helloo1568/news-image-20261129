# Sum up 29 November's world news in one image

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/helloo1568/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/helloo1568/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

Entry for the make.fun bounty
[news-image-20261129](https://make.fun/bounty/news-image-20261129)
— $100 USDC, top 50 entries share the prize (1st $20).

## What it is

`main.py` draws a 1024×1024 PNG newspaper front page,
"The World in One Image", summarising Sunday 29 November 2026 in
five stories: Spain's election, the Kamchatka earthquake, Pakistan's
troop deployment to Saudi Arabia, Netanyahu's rotation offer, and
the Peru helicopter crash. See [NEWS.md](NEWS.md) for the five
stories and their sources.

## Run it

```sh
python3 main.py /output/entry.png
```

- No network access, no input files: all text is embedded in
  `main.py`. Output is deterministic — two runs produce
  byte-identical PNGs (verified: SHA-256
  `001ee354cc4fd9a0b2906030fc93677f30fdf5837340be63e4f2704073d002d7`).
- Output: 1024×1024 PNG, 130,142 bytes (limit: 1 MiB, 1024×1024).
- Requires Python 3.13 and Pillow plus DejaVu fonts to draw from
  scratch. Local testing was done on Python 3.12.3 / Pillow 10.2.0;
  re-verify on Python 3.13 before submitting. If Pillow or the fonts
  are missing, main.py copies the pre-drawn entry.png (byte-identical)
  instead, using only the standard library.

## Licence

MIT — see [LICENSE](LICENSE). Fill in the copyright holder name
(your GitHub username) before creating the repository.
