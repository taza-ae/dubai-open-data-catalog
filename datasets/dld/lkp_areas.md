# Lookup Dubai Community Areas

<p dir="rtl" lang="ar">بيانات مرجعية عن مناطق ومجتمعات دبي</p>

Lookup list of Dubai community areas, with Land Department area ID, municipality number and community names in English and Arabic.

| | |
|---|---|
| Publisher | Dubai Land Department |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | monthly (as published: at source “Others”; to the portal “Monthly”) |
| Format stated | csv |
| Columns | 4 |
| Official page | [https://data.dubai/en/l/465592](https://data.dubai/en/l/465592) |
| API address | `https://apis.data.dubai/open/dld/dld_lkp_areas-open-api` (needs a key from the portal) |
| Dataset key | `dld_lkp_areas` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dld-transactions/dld_lkp_areas-open` (now opens the portal's home page) |
| First published | 2025-03-12 |

**The publisher's description, first sentence:**

> This dataset provides a reference list of Dubai community, areas records, including Land Department area IDs, Dubai Municipality numbers, and community names in English and Arabic.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `area_id` | numeric | 22 | mix | primary | the community code(land department coding) |
| 2 | `name_en` | nvarchar | 200 | mix |  | the community's name in english. |
| 3 | `name_ar` | nvarchar | 200 | mix |  | the community's name in arabic. |
| 4 | `municipality_number` | nvarchar | 3 | mix |  | the community code(dubai municipality coding) |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
