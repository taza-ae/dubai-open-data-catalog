# Inspection Grade Range

<p dir="rtl" lang="ar">نطاق درجات التفتيش في المدارس الخاصة بدبي</p>

Link between each private school and its inspected grade range, with the range described in English and Arabic and a display order.

| | |
|---|---|
| Publisher | Knowledge and Human Development Authority |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | real time (as published: at source “RealTime”; to the portal “OnDemand”) |
| Format stated | csv |
| Columns | 6 |
| Official page | [https://data.dubai/en/l/465272](https://data.dubai/en/l/465272) |
| API address | `https://apis.data.dubai/open/khda/khda_inspection_grade_range-open-api` (needs a key from the portal) |
| Dataset key | `khda_inspection_grade_range` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/khda-schools/khda_inspection_grade_range-open` (now opens the portal's home page) |
| First published | 2020-04-26 |

**The publisher's description, first sentence:**

> This dataset lists the inspected grade range for private schools in Dubai, linking each school and education center to a standardized grade range in English and Arabic, and an order value for display.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `educationcenterid` | int | 32,0 | english |  | the identifier for education center |
| 2 | `schoolid` | int | 32,0 | english |  | the identifier for school in khda school inspection system |
| 3 | `graderangeid` | int | 32,0 | english |  | the identifier for the grade range |
| 4 | `graderangedesc` | nvarchar | 200 | english |  | the grade range description  in english |
| 5 | `graderangedescar` | nvarchar | 200 | arabic |  | the grade range description  in arabic |
| 6 | `graderangeorder` | int | 64,0 | english |  | the id to show the grade range in order. |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
