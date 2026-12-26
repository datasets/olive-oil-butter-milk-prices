A kilo of extra virgin olive oil cost €9.03 at the mill in Spain in January 2024. In the week to 13 December 2026 it cost €3.05. This dataset has European Commission prices for olive oil, butter, cheese, milk powder and milk. They are what mills, dairies and farmers get, not what shops charge.

## What stands out

- **In December 2026 Spanish olive oil was at its cheapest since April 2021.** It cost €1.96 a kilo in July 2020, more than four times that by January 2024, and then lost two-thirds of its price. The Commission [ties the peak](https://agriculture.ec.europa.eu/document/download/e1a6bce8-efe4-4425-ae4b-9b310277034c_en?filename=short-term-outlook-autumn-2024_en.pdf) to two seasons of historically low EU production.
- **Italian oil stayed dear for much longer.** In May 2025 the Italian average was €9.60 a kilo and the Spanish €3.49, for the same grade. In the week to 13 December 2026 Italy's was €4.31.
- **Butter halved in two years.** The EU average went from €7.88 a kilo in December 2024, the highest since the series starts in 2001, to €3.82 in the week to 20 December 2026.
- **Milk is down on the year.** EU farmers got €46 per 100 kg in October 2026, against €52 a year earlier and a record €58 in December 2022. Prices ran from €39 in Latvia to €66 in Malta.

## Data

Prices are in euros per 100 kg, as published, and per kilogram where that is easier to read. For euros per tonne, multiply the 100 kg price by ten.

- `data/olive-oil-national.csv`: weekly national averages by grade, for Spain and Greece since July 2017, Italy since October 2017, Portugal since January 2024 and Croatia since May 2026, plus two weeks in 2018.
- `data/olive-oil-markets.csv`: the same by market, such as Jaén or Bari, since June 2010.
- `data/dairy-products-eu.csv`: weekly EU averages for butter, four cheeses and three milk powders, since January 2001.
- `data/raw-milk-by-country.csv`: monthly price paid to farmers for cow's milk, since January 1977 for the longest series.
- `data/raw-milk-eu.csv`: the EU average for milk, since July 2013.

## Caveats

- **These are not shop prices.** [EU rules](https://www.legislation.gov.uk/eur/2017/1185/annex/I/2017-04-20) ask for olive oil in bulk, at the mill or factory, and for butter and cheese at the dairy, without transport or storage.
- **Prices are not adjusted for inflation.**
- **Butter and cheese averages count the UK until the end of 2015 and leave it out from 2016.** The Commission changed the weights and the list of countries at the same time. Cheddar drops 9% in the week of the change.
- **Some weeks are missing**, mostly around holidays. Portugal's olive oil averages have long gaps.
- **A few market prices look like typing slips**, such as €0.86 a kilo for virgin oil in Cosenza in January 2024 and €29.34 in Malta in February 2014. They are kept as published.
- **Milk is priced as delivered**, so countries with richer milk get more per 100 kg. The latest month is mostly estimates, marked in the data. Luxembourg's prices have been withheld since 2019.

## Source and licence

European Commission, Directorate-General for Agriculture and Rural Development: [olive oil market prices](https://agriculture.ec.europa.eu/data-and-analysis/markets/price-data/price-monitoring-sector/olive-oil_en) and [historical milk and dairy prices](https://agriculture.ec.europa.eu/data-and-analysis/markets/overviews/market-observatories/milk_en), retrieved 26 December 2026. The Commission [licenses its content](https://commission.europa.eu/legal-notice_en) under CC BY 4.0, and so is this dataset. We reshaped the tables and added prices per kilogram. Credit: European Commission, DG AGRI.

For world prices, see the [FAO Food Price Index](https://datahub.io/core/food-price-index).

## Upkeep

Updated weekly by a job that checks both files on Tuesdays and Fridays. Figures quoted here and on the charts are as of 26 December 2026.
