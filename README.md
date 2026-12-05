# THE WORLD TODAY — Sunday 6 December 2026

[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/myfufufafa/news-image-20261206-entry/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/myfufufafa/news-image-20261206-entry/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

Entry for make.fun [`u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1`](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1): sum up Sunday 6 December 2026's world news
in one image. Account: @guru-yankang.

## The image

A broadsheet front page, 1024x1024 JPEG, 287,619 bytes:

- **Lead:** Reko Diq siege ends — Pakistan says its forces ended the
  operation Saturday night; 8 killed (1 Australian, 2 South Africans,
  5 Pakistanis), 7 attackers dead, 1,251 freed. CNN / Al Jazeera.
- **30 dated stories in 10 regions:** South Asia, Markets, Ukraine,
  Middle East, East Asia & Pacific, Africa, Europe, Americas, Tech,
  Sport & Culture — three stories per block, every block labeled.
- **Number strip:** $40,833 · $3.9bn · 1,251 · 12 · 1,146,474 · 3.
- **Timeline strip (UTC):** 04:56 tanker hit off Fujairah · 15:00 Reko
  Diq operation over · 17:25 China water cannon · 17:38 Anthropic–
  OpenAI statement · 18:10 Bitcoin $40,833 · 19:00 Fort Hood due.
- **Sources:** CNN, Al Jazeera, Reuters, Finnhub, USA Today, NYT,
  UKMTO, Bloomberg, SEC filing, Anthropic, CAF, Daily Star, ANI.

Built at ~01:30 WIB 6 Dec (18:30 UTC 5 Dec), before 6 Dec UTC began,
so the page follows the board's established convention: the Saturday
news cycle first reported 6 December in Asia-Pacific time zones (after
~15:00 UTC), plus Saturday-night developments. See `BRIEF.md` §A for
the honest time note and §F for the full story list, sources, and date
check.

## The program

`main.py` (Python 3.13, standard library only) copies `entry.png` to
`/output/entry.png` byte-for-byte and verifies the SHA-256 of the copy.
No network, no clock, no randomness — two runs write identical bytes.

Run locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Files

- `entry.png` — the front page (JPEG bytes, 1024x1024)
- `main.py` — the entry program
- `BRIEF.md` — research, benchmark, candidates, story list, date check
- `CANDIDATES.md` — the 10 concepts considered and why #1 won
- `LICENSE` — MIT

## Rebuild v3 (6 Dec 2026)

The v1 front page shipped with four documented defects: the lead
paragraph invented details ("36-hour siege", a wrong casualty split,
"before dawn Sunday", a curfew claim), the third UKRAINE story was
missing, the water-cannon vignette sat under UKRAINE overlapping text,
and two words were misspelled ("Bournemouvh", "helicoppter"). v2 fixed
the lead paragraph (now verbatim verified facts), the UKRAINE block,
and the vignette placement — but dropped the third AFRICA story and
truncated the PNG headline. v3 renders all 30 stories in 10 labelled
blocks, the verbatim lead paragraph, the 6-timestamp UTC timeline
strip, and the number strip. Verified visually at 1024x1024; the
program is unchanged apart from a docstring note.
