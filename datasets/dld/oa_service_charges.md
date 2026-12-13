# Owners Association Service Charges

<p dir="rtl" lang="ar">رسوم خدمات عضوية لجنة المُلاك</p>

Approved owners association service charges for jointly owned projects, with community, project and property group names, unit usage type, budget year, service category and management company.

| | |
|---|---|
| Publisher | Dubai Land Department |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | yearly (as published: at source “Yearly”; to the portal “Yearly”) |
| Format stated | csv |
| Columns | 19 |
| Official page | [https://data.dubai/en/l/466633](https://data.dubai/en/l/466633) |
| API address | `https://apis.data.dubai/open/dld/dld_oa_service_charges-open-api` (needs a key from the portal) |
| Dataset key | `dld_oa_service_charges` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dld-records/dld_oa_service_charges-open` (now opens the portal's home page) |
| First published | 2023-10-03 |

**The publisher's description, first sentence:**

> This dataset provides approved owners association service charges for jointly owned real estate projects in Dubai.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `master_community_id` | numeric | 10 | english | primary | master community id of the owner association |
| 2 | `master_community_name_en` | nvarchar | 200 | english |  | master community of the owner association in english |
| 3 | `master_community_name_ar` | nvarchar | 200 | arabic |  | master community of the owner association in arabic |
| 4 | `property_group_id` | numeric | 10 | english | primary | owner accosiation id |
| 5 | `property_group_name_en` | nvarchar | 200 | english |  | owner accosiation name in english |
| 6 | `property_group_name_ar` | nvarchar | 200 | arabic |  | owner accosiation name in arabic |
| 7 | `project_id` | numeric | 10 | english | primary | project id to which the owner association is belong |
| 8 | `project_name` | nvarchar | 200 | mix |  | project english name to which the owner association is belong |
| 9 | `usage_id` | numeric | 10 | english | primary | usage id of the units concerned in the service charges |
| 10 | `usage_name_en` | nvarchar | 200 | english |  | usage of the units concerned in the service charges in english |
| 11 | `usage_name_ar` | nvarchar | 200 | arabic |  | usage of the units concerned in the service charges in arabic |
| 12 | `budget_year` | numeric | 4 | arabic | primary | the year in which the service charges were approved |
| 13 | `service_cost` | decimal | 10,2 | english |  | the service charge per squre feet |
| 14 | `service_category_id` | numeric | 10 | english | primary | the category id of the service |
| 15 | `service_category_name_en` | nvarchar | 200 | english |  | the category id of the service in english |
| 16 | `service_category_name_ar` | nvarchar | 200 | arabic |  | the category id of the service in arabic |
| 17 | `management_company_id` | numeric | 10 | english |  | the id of the company managing the owner association |
| 18 | `management_company_name_en` | nvarchar | 200 | english |  | the id of the company managing the owner association in english |
| 19 | `management_company_name_ar` | nvarchar | 200 | arabic |  | the id of the company managing the owner association in arabic |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
