# World News 25 November 2026 in One Image

[![make.fun · news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/yp295/world-news-25-nov-2026/rank.svg)](https://make.fun/bounty/news-image-20261125/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/yp295/world-news-25-nov-2026/reward.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)

One picture that sums up Wednesday, 25 November 2026 — built for the
[make.fun bounty "Sum up 25 November's world news in one image"](https://make.fun/bounty/news-image-20261125).

![World news, 25 November 2026](news.png)

## What the image shows

A front page drawn entirely in code: a serif masthead naming the day,
a timeline of the day in UTC, the day in six numbers, a breakdown of
where the news came from, a world map with the 13 lead stories pinned,
13 numbered story cards, 28 more stories in the "Also" list, a small
"More verified 25 Nov news" box beside card 13 that carries four extra
items — the UNAIDS HIV warning, the EU's €50bn AI fund, the Hanoi
hot-pot blast and Ronaldo's 987th career goal — plus a date-check box
that names the look-alike stories from 24 November and the events that
had not happened yet. 41 stories in total, every one of them an event
of 25 November 2026, each with its source and a CONFIRMED / OFFICIAL /
REPORTED label.

Two layouts were rendered and compared before this one was chosen.
The alternative gave the Shenzhou-24 launch a half-page lead card,
but it squeezed the "Also" list into three narrow columns where most
items were cut off mid-sentence. The full-newspaper layout keeps all
28 "Also" items readable, so it is the one submitted here.

### The 13 lead stories

1. **Shenzhou-24 launches** — a Long March-2F lifts off from Jiuquan;
   Muhammad Zeeshan Ali of Pakistan becomes the first foreign visitor
   to China's Tiangong station. (Reuters, CONFIRMED)
2. **Houthis threaten Jeddah ports** — the Saudi-led coalition warns
   Hodeidah to evacuate, then strikes it; the Houthis claim hits on
   Jeddah and Jazan ports, with minor damage in Jazan. (Reuters,
   CONFIRMED)
3. **Australia–Solomon Islands security pact** — Canberra signs a pact
   making Australia the Solomons' main security partner, as the
   Solomons end their secret defence pact with China. (AP, CONFIRMED)
4. **North Korea expels a Swiss diplomat** — Pyongyang orders the head
   of Switzerland's newly opened office out within 48 hours and shuts
   the office. (AP, CONFIRMED)
5. **Australia inflation 4.9%** — October CPI jumps past forecasts,
   core inflation 3.8%, the fastest since 2024; a December rate rise
   is now on the table. (Reuters, OFFICIAL)
6. **Australia apologises to LGBTQ veterans** — Canberra says sorry
   for decades of discrimination, purges and sackings of LGBTQ service
   members. (Reuters, OFFICIAL)
7. **Ex-Sydney policeman guilty of double murder** — a jury convicts
   Beau Lamarre-Condon of shooting TV presenter Jesse Baird and Luke
   Davies in February 2024. (BBC, CONFIRMED)
8. **M5.1 quake shakes the Philippines** — a tremor off Panay at
   07:29 local time, felt in Iloilo and Bacolod; schools close for
   checks, no casualties. (PHIVOLCS, CONFIRMED)
9. **Iowa lead blast succeeds** — the US Army detonates 9,500 lb of
   ageing lead azide; air monitors read 0.0 lead, no damage, no broken
   windows. (NPR, CONFIRMED)
10. **Asian stocks plunge** — Kospi −6.2%, Taiwan −4.8%, Nikkei −2.8%
    as a new US tariff probe looms and the AI rally deflates. (Reuters,
    CONFIRMED)
11. **Israel strikes a Gaza flat, 4 killed** — an apartment in
    Al-Shati camp is hit; the dead are a Hamas internal-security chief,
    his wife and two daughters. (Reuters, CONFIRMED)
12. **US unveils tariffs on 14 partners** — China 20%, Vietnam up to
    35%, India 25% in a Section 301 plan; public comment runs to
    5 January. (Reuters, CONFIRMED)
13. **US GDP 4.3%** — third-quarter growth is revised up from 3.4%;
    core PCE inflation is 3.3%; markets now price a December Fed rate
    rise at 97–99%. (BEA, OFFICIAL)

### The day in numbers

- **00:18** — Shenzhou-24 launch, UTC
- **4.9%** — Australia inflation
- **4.3%** — US Q3 GDP
- **5.1** — Philippines quake magnitude
- **9,500 lb** — lead azide detonated in Iowa
- **490,334** — Russian soldiers dead, per leaked Rosstat data

## How the entry works

`news.png` is the finished 1024×1024 image (197,165 bytes).
`main.py` is a small Python 3 program, standard library only, that
copies it byte for byte to the output path and checks the SHA-256
fingerprint before and after the copy:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png, identical to news.png
```

The image was rendered from scratch with Pillow by `build_25.py`
(kept in the working folder, not part of this repository): masthead,
strips, map, cards and every illustration are vector shapes drawn in
code. No photograph appears anywhere in it; see `PHOTO_CREDITS.md`.

## Date discipline

Only events that happened, or were first reported, on 25 November
2026 are shown as that day's news. The date-check box on the image
lists the traps explicitly: stories from 24 November (the Houthi
strike on Riyadh's PIF Tower, the Shenzhou-24 crew announcement, the
Nvidia −7% fall, the killing of Hamas chief Abu Nahel, the Nepal M5.3
quake, the turkey pardon, the BBC Verify Taiwan AI story published at
23:05 UTC, Sinner's knee surgery, the Thomas Markle charge) and events
still ahead on 26 November and later (US Thanksgiving, the Spain
election on 29 November, the Fed decision on 8–9 December, the USTR
tariff comment deadline on 5 January).

One event is dated by its local time, as the bounty allows ("in any
time zone"): the Philippines earthquake struck at 07:29 Philippine
time on 25 November, which is 23:29 UTC on 24 November. The card
says so plainly.

## Sources

Every story was checked against its original reporting before it
went on the page: Reuters, AP, BBC, PHIVOLCS, BEA, UEFA, Xinhua, NPR,
Al Jazeera, The Guardian, Radio Nigeria, UPI, NCRI and One Turn.
Where a story first surfaced a day earlier and only gained an update
on the 25th, the card carries the update, not the older event — the
Hodeidah escalation, for example, is new on the 25th; the Riyadh
tower strike it follows happened on the 24th and is named only in
the date-check box.

## License

MIT — see [LICENSE](LICENSE).

SPDX-License-Identifier: MIT
