# The Monday Page — 7 December 2026

[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/rungkad1111/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/rungkad1111/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)

Built for the [make.fun bounty "Today's News in One Image"](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202).

A program that writes ONE newspaper-style image (PNG, 1024×1024)
summing up the world news of Monday 7 December 2026, like a newspaper
front page: a lead story, smaller stories with sourced facts, small
scenes drawn in code, an ALSO ON strip, a TODAY agenda line and a
DATE CHECK line.

## How it works

- `render.py` draws `entry.png` with Pillow from the audited news data
  in the file (run locally: `python3 render.py`). All facts were
  verified against published reports (AP, Reuters, CNN, WSJ, AFP,
  The Times, SCMP); no outcome is invented — the Eisenkot deadline is
  reported as a deadline, not a result.
- `main.py` (standard library only, no network) copies the committed
  `entry.png` to the output directory, as the competition harness
  requires: it writes one image to `/output/entry.png`.

## Stories on the page

1. **Lead — Israel:** Gadi Eisenkot's midnight deadline to form a
   government and end the Netanyahu era (AP / Reuters / CNN).
2. **Gaza:** Israeli strike kills Hamas military chief Nafiz Subaih
   (Reuters / NPR).
3. **The Gulf:** US probes friendly fire in the F-16 loss near the
   Strait of Hormuz (The Wall Street Journal).
4. **Asia:** Sri Lanka arrests 120 in a Chinese-tipped scam crackdown
   (AFP).
5. **London:** MI6 chief Blaise Metreweli warns of AI peril
   (Reuters / The Times).
6. **Brazil:** President Lula back at work on Monday after skin
   surgery (AFP).
7. **Also on Monday:** US H-1B/PERM audit; Bondi arrest; China's
   space weapon test; Nigeria attacks; Fujian tunnel fire; Trump
   invites Tinubu and Ruto to the G20 in Miami.

## License

MIT
