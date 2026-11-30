# Sunday 29 November 2026 — The World in One Day: Giant Map Edition

[![rank](https://make.fun/bounty/news-image-20261129/rank/akbare12/news-29-b45.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/bounty/news-image-20261129/reward/akbare12/news-29-b45.svg)](https://make.fun/bounty/news-image-20261129)
[![bounty](https://make.fun/bounty/news-image-20261129/badge/akbare12/news-29-b45.svg)](https://make.fun/bounty/news-image-20261129)

One image that sums up Sunday 29 November 2026: 43 stories across 12
regions. The left half of the page is one giant WHERE IT HAPPENED map
with 13 numbered pins; the right half leads with Spain's election win
and a six-number day-in-numbers strip; cards 2–13 sit in a 4×3 grid
under both columns, then 30 one-line briefs, a red DATE CHECK box and
the HOW SURE legend.

## The day at a glance

- **Spain swings right.** PP 132 + UPN 2, Vox 52, Others 48, PSOE 116:
  PP + UPN + Vox = 186 of 350 seats, past the 176 majority. Sánchez
  concedes after 8 years; Congress meets 23 Dec. Turnout over 79%,
  highest since 1982.
- **Hormuz, Iran says:** 3 tankers hit mines — CLAIM, not verified;
  the US says the main lanes are clear.
- **Kyiv:** Zelensky offers a ceasefire on the current front line.
- **Space:** Shenzhou-23 lands with Pakistan's first astronaut; SpaceX
  launches the Cygnus XL cargo ship to the ISS.
- **Europe votes:** Swiss voters ease arms-export limits (54.3% yes);
  Ecuador votes early for mayors; Crete sees 2,027 migrant arrivals
  in one day.
- **Also:** Italy beat Spain to win a 4th straight Davis Cup.

## How the image is built

`draw.py` (Pillow, build time only) draws the whole 1024×1024 front
page deterministically — run it twice and the bytes are identical
(188,154 bytes, under the 1 MiB cap). The giant map on the left half
uses simplified continent outlines with 13 numbered pins; every pin
number matches its picture card below.
`main.py` is standard library only: it copies `entry.png` into
`MAKEFUN_OUTPUT_DIR`. The grader runs stdlib-only, so the entry
program imports nothing beyond `os` and `shutil`.

## Facts and sources

43 stories = 13 drawn cards + 30 briefs; 12 regions; every card and
brief carries its source. Badge meanings: OFFICIAL is an authority's
word, CONFIRMED is 2+ outlets, REPORTED is witnesses or one outlet,
CLAIM is one side, unverified. Times are UTC. The DATE CHECK box
keeps out what is not Sunday's news (Sat 28) and what had not
happened yet (Mon 30: Duterte ICC trial opens).
