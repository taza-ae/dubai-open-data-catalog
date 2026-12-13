# Water Supply in Million Imperial Gallons per Day

<p dir="rtl" lang="ar">إمدادات المياه بالمليون جالون إمبراطوري يومياً</p>

Monthly water supply in million imperial gallons per day from desalination and reverse osmosis plants, by station, with a cumulative total for each year and month.

| | |
|---|---|
| Publisher | Dubai Electricity and Water Authority |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | yearly (as published: at source “Annually”; to the portal “Annually”) |
| Format stated | csv |
| Columns | 11 |
| Official page | [https://data.dubai/en/l/471010](https://data.dubai/en/l/471010) |
| API address | `https://apis.data.dubai/open/dewa/dewa_water_supply_mig-open-api` (needs a key from the portal) |
| Dataset key | `dewa_water_supply_mig` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dewa-consumption/dewa_water_supply_mig-open` (now opens the portal's home page) |
| First published | 2020-07-01 |

**The publisher's description, first sentence:**

> This dataset provides monthly water supply volumes, measured in million imperial gallons per day (MIG), produced by Dubai Electricity and Water Authority (DEWA) desalination and reverse osmosis plants, including station-level outputs and the cumulative monthly total by year and month.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `year` | number | 4 | english | primary | year for which the data is reported |
| 2 | `month` | varchar | 10 | english | primary | name of desalination stations |
| 3 | `d_station` | number | 20 | english | primary | name of desalination stations |
| 4 | `e_station` | number | 20 | english | primary | name of desalination stations |
| 5 | `g_station` | number | 20 | english | primary | name of desalination stations |
| 6 | `k_station` | number | 20 | english | primary | name of desalination stations |
| 7 | `l_station` | number | 20 | english | primary | name of desalination stations |
| 8 | `m_station` | number | 20 | english | primary | name of desalination stations |
| 9 | `g_station_ro_reverse_osmosis_plant` | number | 20 | english | primary | name of desalination stations |
| 10 | `palm_jumeirah_ro_reverse_osmosis_plant` | number | 20 | english | primary | name of desalination stations |
| 11 | `cumulative_supply_for_the_month_mig` | number | 20 | english | primary | total water supplied by each station and from all stations during the month |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
