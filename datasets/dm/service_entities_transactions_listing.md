# Service Entities Transactions Listing

<p dir="rtl" lang="ar">قائمة معاملات طلبات التصاريح بحسب جهة الخدمة</p>

Transaction-level permit applications handled by service entities, with project and parcel identifiers, application numbers, submission and completion dates and initial and final status decisions.

| | |
|---|---|
| Publisher | Dubai Municipality |
| Kind | dataset |
| Theme on the portal | Trade |
| Updated | real time (as published: at source “RealTime”; to the portal “Monthly”) |
| Format stated | txt |
| Columns | 10 |
| Official page | [https://data.dubai/en/l/469104](https://data.dubai/en/l/469104) |
| API address | `https://apis.data.dubai/open/dm/dm_service_entities_transactions_listing-open-api` (needs a key from the portal) |
| Dataset key | `dm_service_entities_transactions_listing` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dm-inspections/dm_service_entities_transactions_listing-open` (now opens the portal's home page) |
| First published | 2020-10-01 |

**The publisher's description, first sentence:**

> This dataset provides transaction-level details of permit applications by service entity for projects in Dubai, including project and parcel identifiers, application numbers, submission and completion dates, and initial/final status decisions.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `project_no` | numeric | 22 | english | primary | project number |
| 2 | `parcel_id` | nvarchar | 15 | english |  | represents the parcel id in which the building resides |
| 3 | `application_no` | nvarchar | 100 | english | primary | permit applicatiojn number |
| 4 | `service_entity_id` | numeric | 22 | english | primary | service entity id |
| 5 | `service_entity` | nvarchar | 250 | mix |  | service entity name |
| 6 | `application_submission_date` | date | 10 | english |  | application submission date |
| 7 | `app_completion_date` | date | 10 | english |  | application completion date |
| 8 | `final_status` | nvarchar | 1000 | mix |  | service entity final decision |
| 9 | `initial_status` | nvarchar | 1000 | mix |  | service entity initial decision |
| 10 | `final_status_decision_date` | date | 10 | english |  | service entity final decision date |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
