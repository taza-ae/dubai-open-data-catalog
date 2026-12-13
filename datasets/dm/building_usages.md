# Classifications of Building Usages

<p dir="rtl" lang="ar">تصنيفات استخدامات المباني</p>

Link table that matches each building ID to a usage ID, with a timestamp of the latest data load.

| | |
|---|---|
| Publisher | Dubai Municipality |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | daily (as published: at source “Daily”; to the portal “Monthly”) |
| Format stated | Text File |
| Columns | 2 |
| Official page | [https://data.dubai/en/l/459599](https://data.dubai/en/l/459599) |
| API address | `https://apis.data.dubai/open/dm/dm_building_usages-open-api` (needs a key from the portal) |
| Dataset key | `dm_building_usages` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dm-general/dm_building_usages-open` (now opens the portal's home page) |
| First published | 2019-07-03 |

**The publisher's description, first sentence:**

> This dataset provides building-level usage classifications by linking each building reference number (building_id) to a usage identifier (usage_id).

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `building_id` | decimal | 20,2 | english | primary | building reference number |
| 2 | `usage_id` | number | 4 | english | primary | unique reference for the usage id. connect with the usage master to get the usages description |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
