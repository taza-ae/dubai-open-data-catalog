# Chiller Plant Optimization

<p dir="rtl" lang="ar">تحسين أداء محطات التبريد</p>

Monthly chiller plant energy figures, with kWh and kW per ton for chillers, pumps and cooling towers, alongside cooling demand.

| | |
|---|---|
| Publisher | Dubai Airport Freezone |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | monthly (as published: at source “Monthly”; to the portal “Monthly”) |
| Format stated | csv |
| Columns | 15 |
| Official page | [https://data.dubai/en/l/460489](https://data.dubai/en/l/460489) |
| API address | `https://apis.data.dubai/open/dafz/dafz_chiller_plant_optimization-open-api` (needs a key from the portal) |
| Dataset key | `dafz_chiller_plant_optimization` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dafza-records/dafz_chiller_plant_optimization-open` (now opens the portal's home page) |
| First published | 2020-04-12 |

**The publisher's description, first sentence:**

> This dataset, published by Dubai Airport Freezone (DAFZ), provides monthly chiller plant energy consumption and efficiency indicators, including kWh and kW/ton for chillers, pumps, and cooling towers, along with cooling demand in refrigeration ton-hours.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `year` | numeric | 7 | english | primary | measuring period-year |
| 2 | `month` | nvarchar | 7 | english | primary | measuring period-month |
| 3 | `chillers_kwh` | numeric | 10,2 | english |  | chillers electrical consumption kilowatt per hours. |
| 4 | `primary_pump_kwh` | numeric | 10,2 | english |  | primary pump electrical consumption kilowatt per hours. |
| 5 | `condensor_pump_kwh` | numeric | 10,2 | english |  | condensor pump electrical consumption kilowatt per hours. |
| 6 | `cooling_tower_kwh` | numeric | 10,2 | english |  | cooling tower electrical consumption kilowatt per hours. |
| 7 | `building_secondary_pump_kwh` | numeric | 10,2 | english |  | building secondary pumps electrical consumption kilowatt per hours. |
| 8 | `chillers_kw_per_ton` | numeric | 10,2 | english |  | chillers efficiency  kilowatt per ton |
| 9 | `primary_pump_kw_per_ton` | numeric | 10,2 | english |  | primary pump  efficiency  kilowatt per ton |
| 10 | `condensor_pump_kw_per_ton` | numeric | 10,2 | english |  | condensor pump   efficiency kilowatt per ton |
| 11 | `cooling_tower_kw_per_ton` | numeric | 10,2 | english |  | cooling tower   efficiency kilowatt per ton |
| 12 | `building_secondary_pump_kw_per_ton` | numeric | 10,2 | english |  | building secondary pump   efficiency kilowatt per ton |
| 13 | `plant_trh` | numeric | 10,2 | english |  | building cooling consumption in refrigeration ton hours |
| 14 | `total_plant_kwh` | numeric | 10,2 | english |  | total plant electrical consumption kilowatt per hours. |
| 15 | `total_plant_kw_per_ton` | numeric | 10,2 | english |  | total plant   efficiency kilowatt per ton |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
