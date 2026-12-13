# Building Floor Level Information

<p dir="rtl" lang="ar">معلومات عن طوابق المباني</p>

Floor-by-floor details for buildings, with floor number and type, usage description, number of units and usage area, linked to the building summary by building ID.

| | |
|---|---|
| Publisher | Dubai Municipality |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | daily (as published: at source “Daily”; to the portal “Monthly”) |
| Columns | 8 |
| Official page | [https://data.dubai/en/l/459449](https://data.dubai/en/l/459449) |
| API address | `https://apis.data.dubai/open/dm/dm_building_floor_level_information-open-api` (needs a key from the portal) |
| Dataset key | `dm_building_floor_level_information` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dm-registration/dm_building_floor_level_information-open` (now opens the portal's home page) |
| First published | 2019-08-04 |

**The publisher's description, first sentence:**

> This dataset provides floor-level details for buildings in Dubai, including floor number and type, usage descriptions (English/Arabic), number of units, and associated usage areas, linked via building_id to the building summary dataset.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `building_id` | number | 22 | english | primary | foreign key for building summary information dataset's primary key |
| 2 | `floor_type_english` | text | 100 | english | primary | floor type - arabic like ground, mezzanine, roof service, typical floor |
| 3 | `floor_type_arabic` | text | 100 | arabic |  | floor type - arabic like ground, mezzanine, roof service, typical floor |
| 4 | `floor_no` | number | 22 | english | primary | the sequnec number of the floor |
| 5 | `usage_description_english` | text | 120 | english | primary | the list of usages related to the floor - english |
| 6 | `usage_description_arabic` | text | 120 | arabic |  | the list of usages related to the floor - arabic |
| 7 | `no_of_units` | number | 22 | english |  | no of units for the usage and floor, provide null if count is 0 |
| 8 | `usages_area` | number | 22 | english |  | area of units for the usage and floor, provide null if area is 0 |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
