The United States now buys as much from Taiwan, and almost as much from Vietnam, as it does from China. From January to October 2026 it imported about $250 billion of goods from each. In 2017 China supplied 22% of US goods imports; in 2026 it supplied 8%. This dataset gives US imports, exports and the trade balance by country, each month since January 1985 (the 76 main partners until 1991, every country from 1992), from the US Census Bureau.

## What stands out

- **China's share of US imports has fallen by almost two thirds since 2017**, from 22% in 2017 to 8% in January to October 2026. Imports from China fell from $505 billion in 2017 to $309 billion in 2025.
- **Taiwan and Vietnam took much of it.** Imports from Taiwan rose from $42 billion in 2017 to $201 billion in 2025, and reached $248 billion in the first ten months of 2026. Vietnam went from $46 billion in 2017 to $194 billion in 2025, and $242 billion in the first ten months of 2026.
- **Mexico is the biggest supplier**, with 17% of US goods imports in 2026 so far ($549 billion), ahead of Canada (11%).
- **The deficit has grown by more than half since 2017.** The US goods deficit was $1.2 trillion in 2025, up from $790 billion in 2017. In 2026 so far the biggest deficit is with Vietnam ($226 billion), then Mexico and Taiwan; China is fourth.

## Data

- `data/monthly.csv`: imports, exports and balance with each of 246 partners (countries and territories, plus a few former states such as Yugoslavia and an "unidentified countries" line), one row per country and month since January 1985 (more than 100,000 rows).
- `data/annual.csv`: the same by calendar year. The current year is year to date; `months` says how many months a row covers.
- `data/groups-monthly.csv`: totals for the world and for the Census groupings (EU, continents, USMCA, CAFTA-DR), monthly, plus Advanced Technology Products, a product category rather than a place. Groupings overlap, so don't add them up, and they start at different dates: the world total in 1987, the EU in 1997, CAFTA-DR in 2005. The NAFTA and USMCA rows count imports for consumption rather than general imports.

All values are millions of US dollars, not seasonally adjusted, on the Census basis: imports are general imports at customs value, exports are at free-alongside-ship value. The one seasonally adjusted series is "World, Seasonally Adjusted" in the groups file. From 1985 to 1991 the file lists only the 76 main partners, which together account for about 99% of US imports; from 1992 it lists every country, about 230 a year. Recent months are revised each year when Census publishes its annual revision.

## Source and licence

US Census Bureau, Foreign Trade Division, [U.S. Trade in Goods by Country](https://www.census.gov/foreign-trade/balance/index.html) ([country.xlsx](https://www.census.gov/foreign-trade/balance/country.xlsx)). A work of the US federal government, in the public domain in the United States. Please credit the US Census Bureau.

## Upkeep

Updated monthly by a scheduled job (`scripts/build.py`) after Census publishes each month's trade figures, about five weeks after the month ends. `datapackage.json` records the latest month and the checksum of the file fetched.
