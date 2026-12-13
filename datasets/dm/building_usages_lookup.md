# Building Usages Lookup

<p dir="rtl" lang="ar">دليل استخدامات المباني</p>

Lookup list of building usage types, each with a usage ID and a description in English and Arabic.

| | |
|---|---|
| Publisher | Dubai Municipality |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | daily (as published: at source “Daily”; to the portal “Upon Transaction”) |
| Format stated | Text File |
| Columns | 3 |
| Official page | [https://data.dubai/en/l/459605](https://data.dubai/en/l/459605) |
| API address | `https://apis.data.dubai/open/dm/dm_building_usages_lookup-open-api` (needs a key from the portal) |
| Dataset key | `dm_building_usages_lookup` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dm-general/dm_building_usages_lookup-open` (now opens the portal's home page) |
| First published | 2019-07-03 |

**The publisher's description, first sentence:**

> This dataset provides a lookup list of building usage types, including a unique usage ID and the corresponding descriptions in English and Arabic.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `usage_id` | decimal | 20,2 | english | primary | primary key of the data set |
| 2 | `usage_description_english` | text | 120 | english |  | the list of usages related to the floor - english |
| 3 | `usage_description_arabic` | text | 120 | arabic |  | the list of usages related to the floor - arabic |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
