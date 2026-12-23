Weighted by what it imports, India's average tariff fell from 56% in 1990 to 5% in 2022, and China's from 32% in 1992 to 2%. Lower rates agreed in trade deals are counted where they are known, so these averages are usually below the standard rates countries publish. The data covers 188 countries and territories and the European Union, from 1988 to 2022.

**It stops in 2022, so the US tariff rises of 2025 are not here.** For those, see [US average tariff rate since 1821](https://datahub.io/core/us-average-tariff-rate).

## What stands out

- **Most countries have cut their tariffs since 2000.** About 130 countries outside the EU have figures for both periods. More than four in five had a lower import-weighted average in 2020-2022 than in 2000-2002. The middle country went from 10% to 5%.
- **Brazil's average depends on how you count.** Counting every product equally, it was 13% in both 1995 and 2022. Weighted by imports, it fell from 11% to 7%.
- **Some countries have raised tariffs since 2010.** Counting every product equally, Turkey's went from 2.5% in 2010 to 4.4% in 2021 and 7.5% in 2022. On the same count, Kenya's went from 13% in 2010 to 16% in 2022, and Saudi Arabia's from 3% in 2009 to 6%.

## Data

`data/tariff-rates.csv` has one row per country and year, with six averages in percent: all goods, manufactured goods and primary goods (food, farm products, fuels, ores and metals such as copper), each weighted by imports and as a simple average.

We added two columns. `eu_rate` marks rows that carry the EU's shared tariff. `outlier` marks the 30 clearest cases of a year far out of line with the years around it; it misses some smaller jumps.

## Caveats

- **These are not the standard rates the World Trade Organization (WTO) publishes.** Its averages leave out trade-deal rates and are usually higher. For India in 2022 the [WTO gives](https://www.wto.org/english/res_e/publications_e/world_tariff_profiles23_e.htm) 18% counting every product equally and 11% weighted by imports, against 10% and 5% here. By the WTO's count India's average has risen since 2008, from 13%.
- **Treat the starting points as approximate.** One [World Bank study](https://openknowledge.worldbank.org/entities/publication/6f0f574b-e129-550f-9cda-0a08b8742fb9) using official rates put China's 1992 average, weighted by imports, at 41%, not 32%. China's fall is large either way.
- **Weighted averages understate high tariffs.** A tariff high enough to keep a product out gives that product almost no weight. India's simple average was 10% in 2022, against 5% weighted.
- **Some spikes are faults.** Weighted by imports, the US shows 13.8% in 2019, when duties collected were 2.6% of imports, and Nepal shows 422% in 2008. They are kept as published and marked in `outlier`.
- **Small rises and falls can be noise.** The World Bank says missing information on trade agreements can bias tariff data. Mexico's weighted average jumps from 5% to 15% and back to 3% between 2002 and 2004.
- **The US figure looks too low after 2018.** It is 1.5% for 2022, when duties collected were 2.8% of imports.
- **EU members share one tariff** and have identical rows, so count the EU once. Most older members have no rows before 2000, and Luxembourg has none.
- **Years are missing**, and only 14 countries have figures for 1990. There is no world average in the source.

## Source and licence

World Bank, [World Development Indicators](https://data.worldbank.org/indicator/TM.TAX.MRCH.WM.AR.ZS): World Bank staff estimates from UNCTAD's TRAINS database and the World Trade Organization's tariff databases. Licensed [CC BY 4.0](https://datacatalog.worldbank.org/public-licenses#cc-by). We joined six series and added two columns. Retrieved 23 December 2026.

## Upkeep

Updated annually at best, and checked monthly: there has been no new year since 2022. The World Bank adds tariff years at irregular intervals and last announced new tariff figures in [December 2024](https://datatopics.worldbank.org/world-development-indicators/release-note/dec-2024.html). The job rebuilds the file with `scripts/build.py` and publishes any change that passes a data check.
