[![make.fun · news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/zenoonne/news-image-20261125/rank.svg)](https://make.fun/bounty/news-image-20261125/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/zenoonne/news-image-20261125/reward.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)

# news-image-20261125 — Wednesday 25 November 2026 in one image

A single 1024×1024 newspaper front page that sums up the world news of
**Wednesday 25 November 2026**: a huge dated masthead, a numbers strip, three
big illustrated features, ten medium illustrated features, a numbered list of
twenty more stories, a world map with numbered pins, a Markets & Money box, a
"how sure are we" line, and a DATE CHECK box of other-day stories left off.

## The 33 stories

Events that happened, or were first reported, on 25 November 2026
(full event dates and verifying outlets in [`SOURCES.md`](SOURCES.md)).

**Big features**
1. Cairo/Giza fuel-tanker explosion on the ring road — at least 31 killed.
2. Shenzhou-24: Pakistan's Muhammad Zeeshan Ali reaches China's Tiangong station.
3. A Brooklyn jury convicts Huawei and three units on 10 of 12 counts.

**Medium features**
4. Houthis say they hit the Ras Tanura refinery in Saudi Arabia.
5. Israeli strike on Al-Shati camp kills a Hamas official and his family.
6. Greek general strike; about 15,000 march in Athens.
7. EU and UK fine Firmenich, Givaudan and IFF over a fragrance cartel.
8. Bangladesh raises the garment minimum wage to Tk 17,000.
9. Cambodia and China begin the "Golden Dragon 2026" drills.
10. Solomon Islands names Australia its "primary security partner".
11. Trump proposes new tariffs on 14 partners, including China and the EU.
12. S&P puts Nvidia's rating on CreditWatch Negative.
13. Duran Duran guitarist Andy Taylor dies at 65.

**Also on Wednesday** — Syria (Hasakah bombing), Iraq (court ruling on
Kurdistan oil), Israel (Netanyahu case), Iran (truckers' strike), Bangladesh
(≈140 plants shut; 108 border platoons), India (shares up), Panama (copper mine
hope), Nintendo (Mario Kart World), the US (Mississippi plane crash, Iowa lead
azide, Q3 GDP and inflation, space data centres, San Diego king tides), Spain
(Ábrego García), South Africa (Biovac EU loan), the Amazon (illegal mining),
Germany (Eagle's Nest fire) and global (dollar pause, UN tribunal).

## How to render

```sh
python3 render.py        # writes ./entry.png (1024×1024, deterministic)
node main.ts             # copies ./entry.png to $MAKEFUN_OUTPUT_DIR (or /output)
```

Rendering uses Python + Pillow only — no network — and is deterministic: two
runs produce byte-identical output. `worldmap.py` holds the simplified continent
polygons for the map panel. `main.ts` is the grader entrypoint; it resolves the
output directory from `MAKEFUN_OUTPUT_DIR` (falling back to `/output`) and copies
`entry.png` there.

## Notes

- Exactly 33 stories, each checked for its **event** date (25 Nov 2026), not its
  report date; 9 other-day stories are listed in the DATE CHECK box.
- "THE DAY BY HOURS" was dropped: fewer than four event times could be verified
  against a primary outlet. "MARKETS & MONEY" was kept, with verified figures.

Built for the make.fun bounty [news-image-20261125](https://make.fun/bounty/news-image-20261125).
