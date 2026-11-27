# The World in One Day — 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/a826594789/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/a826594789/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

Entry for the [make.fun bounty "Sum up 27 November's world news in one image"](https://make.fun/bounty/news-image-20261127): a single 1024×1024 newspaper front page covering Friday 27 November 2026.

## What the picture shows

Four stories from that one day, each with its own headline, short
deck and a small flat-colour picture:

1. **Erdogan seals Turkey's part in the Mecca defence pact** —
   President Erdogan approved the joint defence agreement with
   Pakistan and Saudi Arabia, completing Turkey's ratification.
   Signed in Mecca in August, the pact treats an attack on one
   member as an attack on all three. (Reuters, Straits Times,
   Arab News, Hurriyet Daily News)
2. **Final count leaves New Zealand with a hung parliament** —
   The Electoral Commission's final results give the National-led
   coalition 65 of 130 seats, one short of a majority; the new
   centrist Opportunity Party, with seven seats, now holds the
   balance of power. (Reuters, AP, Nikkei)
3. **Seoul sends six rescued fishermen home; one stays** —
   South Korea returned six North Korean crewmen across the sea
   border, 24 days after their boat was found drifting near
   Ulleung Island. A seventh chose to stay and will be protected
   as a defector. (Reuters, Korea Herald, Korea Times, Al Jazeera)
4. **China's stocks post their biggest jump in two years** —
   The Shanghai Composite rose 3.7% and the CSI 300 gained 4.2%,
   their largest daily rises since October 2024, after Beijing
   promised state-backed investors a bigger stabilising role;
   the STAR 50 jumped 15%. (Reuters, CNA, MarketWatch)

## How it is built

`main.py` draws the whole page from scratch with Pillow — type,
rules, flat-colour panels and the four small pictures are all
generated in code. It needs no network, no randomness and no
timestamps, so every run writes the same bytes.

Run it:

```sh
python3 main.py
```

It writes `entry.png` (1024×1024, under 1 MiB) to the directory
named by `MAKEFUN_OUTPUT_DIR`, or to `./out` when that is unset.
The file `entry.png` at the root of this repository is the image
one such run produced.

## Licence

MIT — see `LICENSE`.
