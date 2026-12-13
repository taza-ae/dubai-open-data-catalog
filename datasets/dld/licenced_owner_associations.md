# Licenced Owner Associations

<p dir="rtl" lang="ar">جمعيات الملاك المرخصة</p>

List of licensed owner association management companies, with Arabic and English names, phone, email and coordinates.

| | |
|---|---|
| Publisher | Dubai Land Department |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | when changed (as published: at source “Upon transaction”; to the portal “Monthly”) |
| Format stated | csv |
| Columns | 6 |
| Official page | [https://data.dubai/en/l/465466](https://data.dubai/en/l/465466) |
| API address | `https://apis.data.dubai/open/dld/dld_licenced_owner_associations-open-api` (needs a key from the portal) |
| Dataset key | `dld_licenced_owner_associations` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dld-licenses/dld_licenced_owner_associations-open` (now opens the portal's home page) |
| First published | 2020-09-07 |

**The publisher's description, first sentence:**

> This dataset lists licensed owner association management companies operating in Dubai.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `company_name_ar` | nvarchar | 200 | arabic | primary | owner association name in arabic |
| 2 | `company_name_en` | nvarchar | 200 | english | primary | owner association name in englsih |
| 3 | `phone` | nvarchar | 200 | english | primary | owner association phone no |
| 4 | `email` | nvarchar | 60 | english | primary | owner association email address |
| 5 | `latitude` | numeric | 15,2 | english | primary | plot location (point y) |
| 6 | `longitude` | numeric | 15,2 | english | primary | plot location (point x) |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
