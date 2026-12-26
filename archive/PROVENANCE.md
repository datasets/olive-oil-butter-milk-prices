# Provenance

Two workbooks published by the European Commission, Directorate-General for Agriculture and Rural Development, retrieved 26 December 2026 with User-Agent `DataHub (+https://datahub.io)`. Both are unchanged copies. The weekly job reads the current workbooks from the same pages and doesn't store them here.

| File | Linked from | Source's own date | sha256 |
|---|---|---|---|
| olive-oil-market-prices_en.xlsx | https://agriculture.ec.europa.eu/data-and-analysis/markets/price-data/price-monitoring-sector/olive-oil_en | "Source: Member State notifications, update 21/12/2026." | fd531189d813ab30925d93e230cc2a218661cf9ec874d8398c83da86c824b6c2 |
| eu-milk-historical-price-series_en.xlsx | https://agriculture.ec.europa.eu/data-and-analysis/markets/overviews/market-observatories/milk_en | "Last update" 23 December 2026 | 684420c4ca340e031f6fccfe2057ec94f43c4c324a08c0a6109c571e4aee7261 |

Licence: the Commission's legal notice, https://commission.europa.eu/legal-notice_en (read 26 December 2026): "The Commission's reuse policy is implemented by the Commission Decision of 12 December 2011 on the reuse of Commission documents. Unless otherwise indicated (e.g. in individual copyright notices), content owned by the EU on this website is licensed under the Creative Commons Attribution 4.0 International (CC BY 4.0) licence. This means that reuse is allowed, provided appropriate credit is given and changes are indicated." The Decision is 2011/833/EU. Neither workbook carries a notice of its own.

What the prices are: Implementing Regulation (EU) 2017/1185, Annex I, read as adopted at https://www.legislation.gov.uk/eur/2017/1185/annex/I/2017-04-20. Olive oil: "prices shall correspond to olive oil in bulk, ex-mill for virgin olive oil and ex-factory for other categories". Butter, cheese and milk powder: "products purchased from the manufacturer, excluding any other cost (transport, loading, handling, storage, pallets, insurance, etc.) based on contracts concluded for deliveries within three months".

UK in the dairy averages: the workbook says "As of 1 February 2020, the calculated EU average refers to EU (without UK). For comparison purposes, EU (without UK) averages have also been recalculated for the last 5 years (2016 to 2020)." The `average_includes_uk` column follows that note.

The olive oil workbook lists the week that straddles 1 October twice, at the same price (953 pairs). The build keeps one and stops if two prices for a week ever differ.

Not used: the Commission's JSON API (https://api.tech.ec.europa.eu/agrifood), which has eggs, beef, pigmeat, poultry and cereals. Every request got a 504 or no answer on the evening of 26 December 2026.
