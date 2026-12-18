Germany's lignite power halved in a decade, from 134 TWh in 2015 to 67 TWh in 2025, while solar doubled to 74 TWh and nuclear went from 84 TWh to zero. This dataset has net electricity generation by source and grid load in Germany for every month since January 2015, and for each complete year, from the Bundesnetzagentur's SMARD platform.

## What stands out

- **Coal is fading.** Lignite fell from 134 TWh in 2015 to 67 TWh in 2025 and hard coal from 81 to 28, though both rose again in 2021-2022, a year of weak wind followed by scarce and expensive gas.
- **Nuclear is gone.** Nuclear plants produced 84 TWh in 2015; the last three closed in April 2023.
- **Wind and solar lead.** In 2025 onshore wind produced 107 TWh, solar 74 and offshore wind 26. Renewables made up 60% of net generation in 2024 and 2025, against 34% in 2015 on SMARD's figures.
- **Germany generates less.** Net generation in SMARD fell from 495 TWh in 2015 to 428 TWh in 2025 (the real fall is probably larger, as SMARD's early years miss some plants), while grid load fell from 502 to 466 TWh.

## Data

- `data/annual.csv`: TWh per source for each complete year since 2015, with total generation, the renewable share and grid load.
- `data/monthly.csv`: the same in GWh for every month since January 2015.

Sources: lignite, hard coal, natural gas, nuclear, other conventional, onshore wind, offshore wind, solar, biomass, hydropower, other renewables and pumped storage.

## Caveats

- **Net generation into the public grid.** SMARD shows electricity fed into the general supply network, so it leaves out power plants' own use and much of the generation that industry uses on site. SMARD's early years also did not cover all plants. Totals are therefore lower than the gross figures in official statistics, gas most of all: SMARD has 15 TWh of gas in 2015, against about 61 TWh in gross statistics (see DataHub's electricity-mix dataset). Do not use SMARD's gas series for the trend in gas before about 2019, and use gross statistics for comparisons with other countries.
- **The renewable share is of SMARD's net total.** Because some fossil generation is missing, it runs a few points above the official gross share.
- **Recent months are provisional.** SMARD revises recent data as transmission system operators correct it.

## Source and licence

Bundesnetzagentur, [SMARD.de](https://www.smard.de/en/downloadcenter/download-market-data): realised generation and grid load for Germany, monthly, from SMARD's chart-data API, retrieved 18 December 2026; the responses are archived in `archive/`.

CC BY 4.0. SMARD's [data use page](https://www.smard.de/en/datennutzung) (archived): "Data under a CC BY 4.0 licence may be shared, redistributed and adapted as long as appropriate credit is given. Data from the website www.smard.de should be attributed to 'Bundesnetzagentur | SMARD.de'." Wholesale prices, which SMARD has under licence review, are not included. Credit: "Bundesnetzagentur | SMARD.de".

Changes made here: MWh converted to GWh (monthly) and TWh (annual), complete years summed, and total generation and renewable share computed.

## Upkeep

Living, updated monthly. A GitHub Action (`.github/workflows/update.yml`) runs on the 7th of each month, re-downloads the series, rebuilds `data/`, runs the data gate and commits, and opens an issue so the figures quoted here and in the chart are updated.
