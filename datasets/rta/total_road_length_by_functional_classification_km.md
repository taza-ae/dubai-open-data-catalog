# Total Length of Road by Functional classification, in Kilometers

<p dir="rtl" lang="ar">إجمالي طول الطرق حسب التصنيف الوظيفي، بالكيلومتر</p>

Annual totals of road length in kilometres, by functional classification and sub-classification, with the reporting date.

| | |
|---|---|
| Publisher | Roads and Transport Authority |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | yearly (as published: at source “SFTP - PULL”; to the portal “Annually”) |
| Format stated | Text File |
| Columns | 4 |
| Official page | [https://data.dubai/en/l/469929](https://data.dubai/en/l/469929) |
| API address | `https://apis.data.dubai/open/rta/rta_total_road_length_by_functional_classification_km-open-api` (needs a key from the portal) |
| Dataset key | `rta_total_road_length_by_functional_classification_km` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/roads-and-cars/rta_total_road_length_by_functional_classification_km-open` (now opens the portal's home page) |
| First published | 2024-08-02 |

**The publisher's description, first sentence:**

> This dataset provides annual aggregates of Dubai’s total road length ,in kilometers by functional classification, including carriageway classification and sub-classification, reported by date.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `report_date` | date | 10 | mix | primary | date of reporting |
| 2 | `classification` | nstring | 200 | mix | primary | classification of road by carriageway |
| 3 | `sub_classification` | nstring | 200 | mix | primary | classification of road by function |
| 4 | `length_km` | decimal | 10,2 | mix | primary | length of road in km |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
