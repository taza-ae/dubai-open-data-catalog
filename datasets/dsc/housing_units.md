# Housing Units

<p dir="rtl" lang="ar">الوحدات السكنية</p>

Annual counts of housing units in Dubai by main unit type, covering all geographical areas, with type names in Arabic and English.

| | |
|---|---|
| Publisher | Dubai Data and Statistics Establishment |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | yearly (as published: at source “Annually”; to the portal “On Demand”) |
| Format stated | csv |
| Columns | 4 |
| Official page | [https://data.dubai/en/l/465115](https://data.dubai/en/l/465115) |
| API address | `https://apis.data.dubai/open/dsc/dsc_housing_units-open-api` (needs a key from the portal) |
| Dataset key | `dsc_housing_units` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dsc-statistics/dsc_housing_units-open` (now opens the portal's home page) |
| First published | 2024-07-23 |

**The publisher's description, first sentence:**

> This dataset provides annual counts of housing/residential units in the Emirate of Dubai, classified by main unit type (in both Arabic and English).

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `year` | numeric | 4 | english |  | time reference of data |
| 2 | `unit_type_ar` | nvarchar | 250 | english |  | type of housing units in arabic. it represent a building or part of a building originally intended for the residence of a household or a group of workers or a public dwelling. there are eight main types of residential units in the emirate of dubai. more d |
| 3 | `unit_type_en` | nvarchar | 250 | english |  | type of housing units in english. it represent a building or part of a building originally intended for the residence of a household or a group of workers or a public dwelling. there are eight main types of residential units in the emirate of dubai. more |
| 4 | `count` | numeric | 6 | english |  | number of housing units under each main type. |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
