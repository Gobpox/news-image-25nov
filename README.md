[![make.fun · news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/Gobpox/news-image-25nov/rank.svg)](https://make.fun/bounty/news-image-20261125/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/Gobpox/news-image-25nov/reward.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)

# The World in One Picture — Wednesday 25 November 2026

A make.fun `news-image-20261125` entry: one 1024×1024 image summing up
Wednesday 25 November 2026's world news in the ATLAS layout — a
horizontal four-cell numbers strip under the masthead, three
full-width heroes, a full-width dot-map ribbon whose 13 numbered pins
index the stories below it, ten cards with square 54px medallion
pictograms, and a protected two-column bottom zone (ALSO rail left,
date check + how-sure legend + sources right). Exactly 34 stories,
every story dated to the day. The strap count is computed from the
story table, never hand-typed.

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
half. This edition answers both, in a new structure: the numbers are
a horizontal strip of four separate cells in the masthead zone, each
with its own role label and one line of context (ECONOMY, TRADE,
DISASTER, RESCUE — never one mixed statistics column), and the lower
half is protected by one-line decks everywhere, ALSO sub-lines
carrying only a core figure and a source, and one shared deck size
for heroes and cards. The pictured layer is confirmed-only: the day's
seven single-outlet stories sit in ALSO with a REPORTED chip. The map
ribbon is the page's index — pin numbers match the numbered discs on
the heroes and cards, and the segmented tally bar under the map is
computed from the story table. Map dots are generated from rough
continent ellipses in the same lon/lat projection as the pins, so
every pin sits on land.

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
  text-vs-graphics, medallion frame clearance, masthead including
  the numbers-strip cells, date-check box) all report 0 findings at
  a 3px minimum clearance.
- `gate_300.py` + checklist read by eye: date, heroes, card
  headlines, strip numbers and map pins stand on their own at 300px.
- Two runs of `draw.py` produce byte-identical PNGs.

SPDX-License-Identifier: MIT
