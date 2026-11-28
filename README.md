[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Rafax01x/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Rafax01x/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# The Friday World — 27 November 2026

One image that sums up the world's news of Friday 27 November 2026:
the world itself is the design. A dot-matrix world map drawn from real
Natural Earth land data, with a numbered pin at the real location of
every story — numbered to match the stories below it.

- Lead: banned Blackwell chips found in a Shanghai data centre (Shanghai,
  27 Nov). Bloomberg reports GB300 and GB200 servers at the Yangtze River
  Delta Project, linked to Alice Huang's Megaspeed; how they reached China
  is not established, and Megaspeed denies wrongdoing.
- Then: the Thanksgiving storm that knocks out power to about a million
  and postpones the 100th Macy's parade (New York, 27 Nov), suspected
  militants killing 13 soldiers in Niger (Sanam, 27 Nov), New Zealand's
  coalition falling one seat short of a majority (Wellington, 27 Nov),
  fashion brands shifting $254m of orders from Bangladesh to India (Dhaka,
  27 Nov), oil climbing on Gulf supply fears after tanker attacks
  (Strait of Hormuz, 27 Nov), and the UK pensions 'serious' cyber incident
  (London, 27 Nov).

The map is drawn from Natural Earth 110m land data (public domain),
and every pin sits at the real latitude and longitude of its story.

Every fact was checked in-session against a named source (Bloomberg,
Reuters), and each story carries its own date and source in the image.

`main.py` copies the rendered `entry.png` (1024×1024, under 1 MiB) to
`/output/entry.png` after verifying it is a real PNG inside the limits.
It runs with no input, no network, and writes the same bytes every time.
`build_image.py` is the generator that drew the image (Pillow,
deterministic; it reads the Natural Earth 110m land polygons,
`ne_land.geojson`, fetched at build time and not shipped in the repository).

Entry for the make.fun bounty "Sum up 27 November's world news in one
image": https://make.fun/bounty/news-image-20261127
