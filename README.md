[![make.fun · news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/Gobpox/news-image-25nov/rank.svg)](https://make.fun/bounty/news-image-20261125/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/Gobpox/news-image-25nov/reward.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)

# The World in One Picture — Wednesday 25 November 2026

A make.fun `news-image-20261125` entry: one 1024×1024 image summing up
Wednesday 25 November 2026's world news — 3 heroes, 10 cards and a
21-line ALSO rail: exactly 34 stories, every story dated to the day,
with a date check naming what was excluded and a "not yet" line.
The strap count is computed from the story table, never hand-typed.

## The day

The US proposes new tariffs on 14 trading partners (China capped at
20% if the deal holds, 40% if the truce unravels). A fuel tanker fire
on Cairo's ring road kills at least 31. Shenzhou-24 docks with
Tiangong carrying Muhammad Zeeshan Ali, the first Pakistani in orbit
and the first foreigner aboard the station. Colombian forces free all
76 Cartagena hostages; the Houthis say they hit Saudi Arabia's Ras
Tanura refinery (carried as a claim); US growth is revised up to 4.3%.

## Craft amendments (from the previous edition's verdict)

Edition 24 finished 1W–1D–1L, not a finalist. The jury criticised a
numbers rail that mixed unrelated counts, and small type in the lower
half. This edition answers both: the rail is four separate themed
entries, each with its own label and hairline separator (TRADE,
DISASTER, RESCUE, ECONOMY — never one mixed statistics column), and
the lower half is protected by one-line decks everywhere, ALSO
sub-lines carrying only a core figure and a source, and one shared
deck size for heroes and cards. The pictured layer is unchanged
(date, hero and card headlines, strips, rail numbers) and confirmed-
only: the day's seven single-outlet stories sit in ALSO with a
REPORTED chip.

## Date traps

Eight stories the day indexes repeat from Tuesday are named in the
date check, not printed as Wednesday news: the Huawei verdict, the
CAS Senegal ruling, the Chen Jining probe, the Cuba life-expectancy
fall, the Iraq oilfields order, the leaked Russian war-death data,
the DR Congo aircraft, and the Shuri Castle reopening (Monday).

## Build

`draw.py` renders `entry.png` with Pillow from a single story data
table (strap, region tally and field tally are computed from that
table). Figures live in `figures.json`, the single registry every
panel draws its numbers from. `main.py` is the competition entry
point: it copies `entry.png` to the output directory, standard
library only, deterministic bytes.

## Gates

- `check_numbers.py` passes with no FAIL (exit 0).
- Seven ink-measured audits (text-vs-text, text-vs-line,
  text-vs-graphics, strip, masthead, rail, date-check) all report
  0 findings at a 3px minimum clearance.
- `gate_300.py` + checklist read by eye: date, heroes, card
  headlines and rail numbers stand on their own at 300px.
- Two runs of `draw.py` produce byte-identical PNGs.

SPDX-License-Identifier: MIT
