# Real Estate Projects

<p dir="rtl" lang="ar">المشاريع العقارية</p>

Register of real estate projects, with project, developer and master developer identifiers and names, type, classification, status, dates, completion percentage and escrow agent.

| | |
|---|---|
| Publisher | Dubai Land Department |
| Kind | dataset |
| Theme on the portal | Digital Society |
| Updated | when changed (as published: at source “Upon transaction”; to the portal “Monthly”) |
| Format stated | N/A |
| Columns | 37 |
| Official page | [https://data.dubai/en/l/467654](https://data.dubai/en/l/467654) |
| API address | `https://apis.data.dubai/open/dld/dld_projects-open-api` (needs a key from the portal) |
| Dataset key | `dld_projects` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dld-registration/dld_projects-open` (now opens the portal's home page) |
| First published | 2018-02-16 |

**The publisher's description, first sentence:**

> This dataset provides comprehensive records of real estate projects registered with the Dubai Land Department (DLD), including project identifiers, names, developers and master developers, project type and classification, status, dates, completion percentage, escrow agent, and area and zoning authority details.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `project_id` | numeric | 10 | english | primary | number generated through the system |
| 2 | `project_number` | numeric | 10 | english |  | number generated through the system |
| 3 | `project_name` | nvarchar | 200 | english |  | name that was developed by the developer |
| 4 | `developer_id` | numeric | 10 | english |  | number generated through the system |
| 5 | `developer_number` | numeric | 10 | english |  | number generated through the system |
| 6 | `developer_name` | nvarchar | 200 | english |  | developer_name |
| 7 | `master_developer_id` | numeric | 10 | english |  | number generated through the system |
| 8 | `master_developer_number` | numeric | 10 | english |  | number generated through the system |
| 9 | `master_developer_name` | nvarchar | 200 | english |  | master_developer_name |
| 10 | `project_start_date` | date | 10 | english |  | the expected date for the start of the project |
| 11 | `project_end_date` | date | 10 | english |  | the expected date for the end of the project |
| 12 | `project_type_id` | numeric | 10 | english |  | number generated through the system |
| 13 | `project_type_ar` | nvarchar | 100 | arabic |  | project type in arabic |
| 14 | `project_classification_id` | numeric | 10 | english |  | number generated through the system |
| 15 | `project_classification_ar` | nvarchar | 50 | arabic |  | classification of the project : apartment complex, villas,..etc.. |
| 16 | `escrow_agent_id` | numeric | 10 | english |  | number generated through the system |
| 17 | `escrow_agent_name` | nvarchar | 200 | english |  | is the trustee bank name |
| 18 | `project_status` | nvarchar | 200 | english |  | the project status: active, canceled, canceled at the request of the institution, canceled based on the request of the developer |
| 19 | `project_status_ar` | nvarchar | 100 | arabic |  | the project status: active, canceled, canceled at the request of the institution, canceled based on the request of the developer in arabic |
| 20 | `percent_completed` | numeric | 10,5 | english |  | percentage of completion is calculated by conducting an inspection request for the project |
| 21 | `completion_date` | date | 10 | english |  | completion date expected date of termination of the project |
| 22 | `cancellation_date` | date | 10 | english |  | the date of cancellation date when the cancellation of the project happened |
| 23 | `project_description_ar` | nvarchar | 2000 | arabic |  | project description in which to write any details regarding the project by the auditor in arabic |
| 24 | `project_description_en` | nvarchar | 2000 | english |  | project description in which to write any details regarding the project by the auditor in english |
| 25 | `property_id` | numeric | 10 | english |  | number generated through the system |
| 26 | `area_id` | numeric | 10 | english |  | number generated through the system |
| 27 | `area_name_ar` | nvarchar | 200 | arabic |  | the name of the area on which the project in arabic |
| 28 | `area_name_en` | nvarchar | 200 | english |  | the name of the area on which the project in english |
| 29 | `master_project_ar` | nvarchar | 200 | arabic |  | name of the project's master developer in arabic |
| 30 | `master_project_en` | nvarchar | 200 | english |  | name of the project's master developer in english |
| 31 | `zoning_authority_id` | numeric | 10 | english |  | parcel zoning authority id |
| 32 | `zoning_authority_ar` | nvarchar | 200 | arabic |  | parcel zoning authority arabic name |
| 33 | `zoning_authority_en` | nvarchar | 200 | english |  | parcel zoning authority english name |
| 34 | `no_of_lands` | numeric | 10 | english |  | number of project lands other than the main land |
| 35 | `no_of_buildings` | numeric | 10 | english |  | number of project buildings |
| 36 | `no_of_villas` | numeric | 10 | english |  | number of project villas |
| 37 | `no_of_units` | numeric | 10 | english |  | number of project units |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
