# Service Level Agreement for in Progress Applications

<p dir="rtl" lang="ar">اتفاقية مستوى الخدمة للطلبات قيد الإنجاز</p>

Service level agreement details for permit applications still in progress, with parcel ID, application number, start date, on-time or delayed status and days allowed.

| | |
|---|---|
| Publisher | Dubai Municipality |
| Kind | dataset |
| Theme on the portal | Digital Society |
| Updated | real time (as published: at source “RealTime”; to the portal “Monthly”) |
| Format stated | txt |
| Columns | 5 |
| Official page | [https://data.dubai/en/l/465260](https://data.dubai/en/l/465260) |
| API address | `https://apis.data.dubai/open/dm/dm_inprogress_applications_sla-open-api` (needs a key from the portal) |
| Dataset key | `dm_inprogress_applications_sla` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dm-applications/dm_inprogress_applications_sla-open` (now opens the portal's home page) |
| First published | 2020-10-01 |

**The publisher's description, first sentence:**

> This dataset provides service level agreement (SLA) details for in-progress permit applications, including parcel ID, application number, SLA start date, current SLA status, on time or delayed, and the number of pending days.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `parcel_id` | nvarchar | 15 | english |  | represents the parcel id in which the building resides |
| 2 | `application_no` | nvarchar | 100 | english | primary | permit applicatiojn number |
| 3 | `sla_from_date` | date | 10 | english |  | sla date from which the application submitted to service entity |
| 4 | `sla_status` | nvarchar | 10 | english |  | sla status as ontime or delayed |
| 5 | `sla_days` | numeric | 22 | english |  | no of days the application is pending |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
