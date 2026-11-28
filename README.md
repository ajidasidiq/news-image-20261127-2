# Friday 27 November 2026 — The World in One Day

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/ajidasidiq/news-image-20261127-2/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/ajidasidiq/news-image-20261127-2/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A one-page newspaper front page summing up Friday 27 November 2026's
world news, built for the make.fun `news-image-20261127` bounty.

## What the image shows

- **Lead — no deal in Brussels:** EU leaders fail to agree the €45bn
  Ukraine loan after 12+ hours of talks; the decision moves to December.
- **Gulf of Oman:** the US disables a second ship trying to breach the
  Iran port blockade, as tanker attacks push Brent crude near $97.
- **Yemen / Saudi Arabia:** a Houthi strike hits Aramco's Jazan refinery,
  killing one worker; Saudi-led jets strike Sanaa in reply.
- **Ukraine:** Russia fires 155 drones in one night; 110 are shot down,
  one person is killed in Zaporizhzhia.
- **United States:** a Thanksgiving storm cuts power to 900,000 across the
  East Coast; New York's Macy's parade is put off to Saturday.
- **Congo:** the Ebola outbreak passes 12,000 cases, with 5,904 dead.
- **Also today:** New Zealand's hung parliament (65 of 130 seats), Spain
  votes Sunday with conservatives ahead, Shanghai stocks jump 3.74%.

## How it is made

The poster is drawn from scratch with Pillow (`build_poster.py`): flat
editorial layout and real fonts, so every headline is crisp and legible.
`main.py` copies the finished `entry.png` to the output directory.

## Run it

```sh
python3 build_poster.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
