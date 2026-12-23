# Provenance

Retrieved 23 December 2026 with the User-Agent `DataHub (+https://datahub.io)`. The API gave 16 December 2026 as the last update of World Development Indicators. The sha256 is of the JSON before compression.

| File | URL | sha256 |
|---|---|---|
| `TM.TAX.MRCH.WM.AR.ZS.json.gz` | https://api.worldbank.org/v2/country/all/indicator/TM.TAX.MRCH.WM.AR.ZS?format=json&per_page=20000 | `e8db69f5464020604ab5537ade8ef60d95e3b56e95461e3382f0156a1e72f03c` |
| `TM.TAX.MRCH.SM.AR.ZS.json.gz` | https://api.worldbank.org/v2/country/all/indicator/TM.TAX.MRCH.SM.AR.ZS?format=json&per_page=20000 | `b719dabf130f357751fcee550a12d66fccb290095bfbc89e2dcab3ce599017fc` |
| `TM.TAX.MANF.WM.AR.ZS.json.gz` | https://api.worldbank.org/v2/country/all/indicator/TM.TAX.MANF.WM.AR.ZS?format=json&per_page=20000 | `a1ce7ff4c1043a8299a0f9f1c62e35254fe1f311568d28d5be5952c0333dc1f8` |
| `TM.TAX.MANF.SM.AR.ZS.json.gz` | https://api.worldbank.org/v2/country/all/indicator/TM.TAX.MANF.SM.AR.ZS?format=json&per_page=20000 | `09abfd1a771a0bb2d70498f56adb3f554385d69ead3fbb386d438a693afa3660` |
| `TM.TAX.TCOM.WM.AR.ZS.json.gz` | https://api.worldbank.org/v2/country/all/indicator/TM.TAX.TCOM.WM.AR.ZS?format=json&per_page=20000 | `6e06b235ec3aa1c99eb716d64b266c7a42a4e468fe60b78ad9c7063bd3cfac34` |
| `TM.TAX.TCOM.SM.AR.ZS.json.gz` | https://api.worldbank.org/v2/country/all/indicator/TM.TAX.TCOM.SM.AR.ZS?format=json&per_page=20000 | `94659f24e4451efd9d3991847ce5ea519435d30ff39f7be8e193df4a8056cb20` |
| `countries.json` | https://api.worldbank.org/v2/country?format=json&per_page=400 | `c9acf3932785191a649cbc04c3056af4cf64a236e5c3b49d49be25ddb0440bce` |

## Licence

The API's own metadata for each of the six series (`https://api.worldbank.org/v2/sources/2/series/<code>/metadata?format=json`) gives `License_Type: CC BY-4.0` and `License_URL: https://datacatalog.worldbank.org/public-licenses#cc-by`. That page, read 23 December 2026:

> The Creative Commons Attribution 4.0 International license allows users to copy, modify and distribute data in any format for any purpose, including commercial use. Users are only obligated to give appropriate credit (attribution) and indicate if they have made any changes, including translations.

It adds a term on settling disputes: mediation, then arbitration. The metadata states no further limit for UNCTAD or WTO data. Source field: "Staff estimates; World Integrated Trade Solution system (WITS), World Bank (WB); Trade Analysis and Information System (TRAINS), UN Conference on Trade and Development (UNCTAD); Integrated Data Base (IDB), World Trade Organization (WTO); Consolidated Tariff Schedules (CTS), World Trade Organization (WTO)".

## Access

`api.worldbank.org` has no robots.txt (404). The website `data.worldbank.org` answers scripts with a bot check, so nothing was read from it; it is linked for readers only.

## Pages used for the caveats

- https://datatopics.worldbank.org/world-development-indicators/release-note/dec-2024.html: the last release note to announce new tariff figures. None of the 12 notes from January 2025 to December 2026 announces any.
- https://datatopics.worldbank.org/world-development-indicators/release-note/jul-2025.html: several tariff indicators dropped "because missing information on preferential trade agreements can potentially introduce a bias in the data". The six used here were kept.
- https://datahub.io/core/us-average-tariff-rate: US duties collected as a share of imports, 2.6% in 2019 and 2.8% in 2022 (US International Trade Commission).
