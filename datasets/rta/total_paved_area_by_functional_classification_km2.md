# Total Paved Area by Functional Classification in Square Kilometers

<p dir="rtl" lang="ar">إجمالي المساحة المعبدة حسب التصنيف الوظيفي بالكيلومتر المربع</p>

Annual totals of paved road area in square kilometres, by functional classification and sub-classification, with the reporting date.

| | |
|---|---|
| Publisher | Roads and Transport Authority |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | yearly (as published: at source “SFTP - PULL”; to the portal “Annually”) |
| Format stated | Text File |
| Columns | 4 |
| Official page | [https://data.dubai/en/l/469919](https://data.dubai/en/l/469919) |
| API address | `https://apis.data.dubai/open/rta/rta_total_paved_area_by_functional_classification_km2-open-api` (needs a key from the portal) |
| Dataset key | `rta_total_paved_area_by_functional_classification_km2` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/roads-and-cars/rta_total_paved_area_by_functional_classification_km2-open` (now opens the portal's home page) |
| First published | 2019-11-26 |

**The publisher's description, first sentence:**

> This dataset provides annual totals of paved road area in square kilometers, broken down by functional classification and sub-classification.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `report_date` | date |  | mix |  | date of reporting |
| 2 | `classification` | nstring | 200 | mix |  | classification of road by carriageway |
| 3 | `sub_classification` | nstring | 200 | mix |  | classification of road by function |
| 4 | `area_km2` | decimal | 10,2 | mix |  | area of road paved area in km2 |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
