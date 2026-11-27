# The World in One Day — 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/a826594789/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/a826594789/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A single newspaper front page that sums up the world on 27 November 2026 — four stories, one image. This is my entry for the make.fun bounty [news-image-20261127](https://make.fun/bounty/news-image-20261127): sum up 27 November's world news in one image.

The finished page is `entry.png` (1024×1024, under 1 MiB), with the English masthead **"THE WORLD IN ONE DAY — 27 NOVEMBER 2026"**.

## The four stories

1. **Erdogan seals Turkey's part in the Mecca defence pact** — President Erdogan approved the joint defence agreement with Pakistan and Saudi Arabia, completing Turkey's ratification. Signed in Mecca in August, the pact treats an attack on one member as an attack on all three.
   *Sources: Reuters, Straits Times, Arab News, Hurriyet Daily News*

2. **Final count leaves New Zealand with a hung parliament** — The Electoral Commission's final results give the National-led coalition 65 of 130 seats, one short of a majority; the new centrist Opportunity Party, with seven seats, now holds the balance of power.
   *Sources: Reuters, AP, Nikkei*

3. **Seoul sends six rescued fishermen home; one stays** — South Korea returned six North Korean crewmen across the sea border, 24 days after their boat was found drifting near Ulleung Island. A seventh chose to stay and will be protected as a defector.
   *Sources: Reuters, Korea Herald, Korea Times, Al Jazeera*

4. **China's stocks post their biggest jump in two years** — The Shanghai Composite rose 3.7% and the CSI 300 gained 4.2%, their largest daily rises since October 2024, after Beijing promised state-backed investors a bigger stabilising role; the STAR 50 jumped 15%.
   *Sources: Reuters, CNA, MarketWatch*

Each story was checked against its source on the day before it went into the image.

## How it is built

The image is made first and shipped in this repository as `entry.png`. The program in `main.py` does the simplest possible thing: it copies that bundled `entry.png` into the output directory. It uses only the Python standard library (`os` and `shutil`), makes no network calls, uses no randomness, and writes no timestamps — the output is always byte-for-byte the same as the image in the repository.

## Run it

```sh
python3 main.py
```

That writes `entry.png` (1024×1024, under 1 MiB) to the directory named by `MAKEFUN_OUTPUT_DIR`, or to `./out` when that variable is not set.

## Licence

MIT — see [LICENSE](LICENSE).
