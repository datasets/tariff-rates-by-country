India charged an average tariff of 56% on its imports in 1990 and 5% in 2022. China went from 32% in 1992 to 2%. The data covers 188 countries and territories and the European Union, from 1988 to 2022.

**It stops in 2022, so the US tariff rises of 2025 are not here.** For those, see [US average tariff rate since 1821](https://datahub.io/core/us-average-tariff-rate).

## What stands out

- **Most countries have cut their tariffs since 2000.** Of 130 countries outside the EU with figures for both periods, 104 had a lower average in 2020-2022 than in 2000-2002. The middle country went from 10% to 5%.
- **India's cuts stopped in 2008.** Count every product equally and its average fell from 81% in 1990 to 10% in 2008. In 2022 it was still 10%.
- **Brazil's average is where it was in 1995.** Counting every product equally, it was 13% in both 1995 and 2022.
- **Some countries have raised tariffs since 2010.** Turkey's, counting every product equally, went from 2.5% in 2010 to 4.4% in 2021 and 7.5% in 2022. Kenya, Nigeria and Saudi Arabia are also up.

## Data

`data/tariff-rates.csv` has one row per country and year, with six averages in percent: all goods, manufactured goods and primary goods (food, farm products, fuels, ores and metals such as copper), each weighted by imports and as a simple average.

We added two columns. `eu_rate` marks rows that carry the EU's shared tariff. `outlier` marks 30 rows far out of line with the years around them.

## Caveats

- **Weighted averages understate high tariffs.** A tariff high enough to keep a product out gives that product almost no weight. India's simple average was 10% in 2022, against 5% weighted.
- **Some spikes are faults.** The US shows 13.8% in 2019, when duties collected were 2.6% of imports; Nepal shows 422% in 2008. They are kept as published and marked in `outlier`.
- **Small rises and falls can be noise.** The World Bank says missing information on trade agreements can bias tariff data. Mexico jumps from 5% to 15% and back to 3% between 2002 and 2004.
- **The US figure looks too low after 2018.** It is 1.5% for 2022, when duties collected were 2.8% of imports.
- **EU members share one tariff** and have identical rows, so count the EU once. Most older members have no rows before 2000, and Luxembourg has none.
- **Years are missing**, and only 14 countries have figures for 1990. There is no world average in the source.

## Source and licence

World Bank, [World Development Indicators](https://data.worldbank.org/indicator/TM.TAX.MRCH.WM.AR.ZS): World Bank staff estimates from UNCTAD's TRAINS database and the World Trade Organization's tariff databases. Licensed [CC BY 4.0](https://datacatalog.worldbank.org/public-licenses#cc-by). We joined six series and added two columns. Retrieved 23 December 2026.

## Upkeep

Updated annually at best: the World Bank adds tariff years at irregular intervals and last announced new tariff figures in [December 2024](https://datatopics.worldbank.org/world-development-indicators/release-note/dec-2024.html). A job checks every month, rebuilds the file with `scripts/build.py` and publishes any change that passes a data check.
