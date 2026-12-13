# Land Grants from Mohammed Bin Rashid Housing Establishment

<p dir="rtl" lang="ar">منح الأراضي من مؤسسة محمد بن راشد للإسكان</p>

Record-level list of approved residential land grant applications, with applicant age, gender, marital status, family size, service type and application and approval dates.

| | |
|---|---|
| Publisher | Mohammed Bin Rashid Housing Establishment |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | real time (as published: at source “RealTime”; to the portal “OnDemand”) |
| Format stated | csv |
| Columns | 10 |
| Official page | [https://data.dubai/en/l/466455](https://data.dubai/en/l/466455) |
| API address | `https://apis.data.dubai/open/mrhe/mrhe_mrhe_land_grants-open-api` (needs a key from the portal) |
| Dataset key | `mrhe_mrhe_land_grants` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/mrhe-approvals/mrhe_mrhe_land_grants-open` (now opens the portal's home page) |
| First published | 2020-06-04 |

**The publisher's description, first sentence:**

> This dataset provides record-level information on approved residential land grant applications handled by the Mohammed Bin Rashid Housing Establishment (MBRHE).

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `id` | numeric | 10 | english | primary | id |
| 2 | `service_type_name` | nvarchar | 200 | arabic |  | service_type_name |
| 3 | `application_date` | datetime |  | english |  | application_date |
| 4 | `approved_date` | datetime |  | english |  | approved_date |
| 5 | `application_status_name` | nvarchar | 30 | arabic |  | application_status_name |
| 6 | `applicant_family_count` | numeric | 10 | english |  | applicant_family_count |
| 7 | `applicant_birth_date` | nvarchar | 10 | english |  | applicant_birth_date |
| 8 | `age` | numeric | 10 | english |  | age |
| 9 | `marital_status` | nvarchar | 100 | arabic |  | marital_status |
| 10 | `gender_desc` | nvarchar | 100 | arabic |  | gender_desc |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
