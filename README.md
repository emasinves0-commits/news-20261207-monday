# Monday 7 December 2026 — The World on Monday

[![make.fun bounty](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/emasinves0-commits/news-20261207-monday/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/emasinves0-commits/news-20261207-monday/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)

Entry for the make.fun bounty [Today's News in One Image: sum up Monday 7 December 2026 in a single page](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202).

## What is in the image

A 1024×1024 newspaper front page for Monday 7 December 2026 (UTC):

- **13 Monday stories** across 6 regions, each naming its source and the date 7 December 2026 on the page, plus 6 sourced Monday briefs.
- **Lead story:** Eisenkot presents his government — 47 seats, a 55–54 path with Ra'am support and Joint List abstentions, and a seven-day clock to a Knesset confidence vote that can end Netanyahu's caretaker rule.
- **Secondary leads:** Barrow's declared third term in The Gambia (309,674 votes, 39.31%); Pakistan's facilitator hunt after the 2,000 kg Reko Diq car bomb, with Barrick's work halted; Verstappen's lap-57 pass winning the F1 finale as Antonelli takes the title and McLaren third place by one point.
- **Monday deciders throughout:** Chess Game 11 in Geneva, the Turkish Cypriot count, New Zealand's 189-vote recount, Berlin's five finance ministers at 13:30 GMT, and the Bondi accused in court after Sunday's 15,000-strong memorial.
- **Date discipline:** Sunday results are reported as Monday news with their timing stated in each card; earlier stories (the Hamas chief's killing on 6 Dec, Buffett's death on 1 Dec, the Gaza force on 4 Dec) appear only in a clearly labelled background strip with their true dates.
- 13 drawn scenes, a numbers band with superscript story references, a Monday UTC timeline, and a world map with numbered pins.

## How it runs

`main.ts` copies `entry.png` (shipped beside it) into the output directory using only `node:fs`. The poster is generated deterministically by `gen_monday.py` (Pillow, with `genlib.py` helpers and `continents.json` map data); two renders are byte-identical. No network is used at run time.

## License

MIT — see `LICENSE`.
