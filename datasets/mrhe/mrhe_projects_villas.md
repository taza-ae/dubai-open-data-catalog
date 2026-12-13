# Projects Villas - Mohammed Bin Rashid Housing Establishment

<p dir="rtl" lang="ar">فلل مشاريع مؤسسة محمد بن راشد للإسكان</p>

Villa-level details for housing projects, covering villa type and style, floors, bedrooms, plot and built-up areas, and the project each villa belongs to.

| | |
|---|---|
| Publisher | Mohammed Bin Rashid Housing Establishment |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | real time (as published: at source “RealTime”; to the portal “OnDemand”) |
| Format stated | csv |
| Columns | 9 |
| Official page | [https://data.dubai/en/l/466511](https://data.dubai/en/l/466511) |
| API address | `https://apis.data.dubai/open/mrhe/mrhe_mrhe_projects_villas-open-api` (needs a key from the portal) |
| Dataset key | `mrhe_mrhe_projects_villas` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/mrhe-projects/mrhe_mrhe_projects_villas-open` (now opens the portal's home page) |
| First published | 2020-06-04 |

**The publisher's description, first sentence:**

> This dataset provides villa-level details for housing projects managed by the Mohammed Bin Rashid Housing Establishment (MBRHE), including project description and ID, plot and built-up areas, villa style/type, number of floors, and bedrooms.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `id` | numeric | 10 | english | primary | id |
| 2 | `villa_type` | numeric | 10 | english |  | villa_type |
| 3 | `floor` | numeric | 10 | english |  | floor |
| 4 | `bedroom` | numeric | 10 | english |  | bedroom |
| 5 | `villa_style` | nvarchar | 30 | arabic |  | villa_style |
| 6 | `plot_area` | nvarchar | 30 | english |  | plot_area |
| 7 | `based_area` | numeric | 15,2 | english |  | based_area |
| 8 | `project_id` | numeric | 10,0 | english |  | project_id |
| 9 | `project_desc` | nvarchar | 100 | arabic |  | project_desc |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
