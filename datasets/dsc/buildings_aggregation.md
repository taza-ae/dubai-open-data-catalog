# Completed Buildings across all Geographical Areas of Dubai

<p dir="rtl" lang="ar">إجمالي المباني المنجزة في جميع مناطق إمارة دبي</p>

Annual counts of completed buildings across Dubai's areas by main building type, excluding power plants and service buildings.

| | |
|---|---|
| Publisher | Dubai Data and Statistics Establishment |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | yearly (as published: at source “Annually”; to the portal “On Demand”) |
| Format stated | csv |
| Columns | 4 |
| Official page | [https://data.dubai/en/l/459715](https://data.dubai/en/l/459715) |
| API address | `https://apis.data.dubai/open/dsc/dsc_buildings_aggregation-open-api` (needs a key from the portal) |
| Dataset key | `dsc_buildings_aggregation` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dsc-statistics/dsc_buildings_aggregation-open` (now opens the portal's home page) |
| First published | 2024-07-23 |

**The publisher's description, first sentence:**

> This dataset provides annual counts of completed buildings across all geographical areas of the Emirate of Dubai, broken down by main building type in Arabic and English.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `year` | numeric | 4 | mix |  | time reference of data |
| 2 | `building_type_ar` | nvarchar | 250 | mix |  | type of buildings in arabic. a building is defined as any independent free-standing structure permanently affixed to the land and comprising one or more rooms and has an entrance and should have foundations and walls. buildings in the emirate of dubai are classified into eight significant types. more details on the types and the defintions for each can be found in dsc's statistical frames manual which is available on dsc website. building type floor area ratio has been removed from the main approved types of buildings by dubai municipality and was merged with the multi-story buildings type starting 2019 onwards. |
| 3 | `building_type_en` | nvarchar | 250 | mix |  | type of buildings in english. a building is defined as any independent free-standing structure permanently affixed to the land and comprising one or more rooms and has an entrance and should have foundations and walls. buildings in the emirate of dubai are classified into eight significant types. more details on the types and the defintions for each can be found in dsc's statistical frames manual which is available on dsc website. building type floor area ratio has been removed from the main approved types of buildings by dubai municipality and was merged with the multi-story buildings type starting 2019 onwards. |
| 4 | `count` | numeric | 6 | mix |  | number of buildings under each main type. includes number of completed buildings only excluding the power plants or service buildings. |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
