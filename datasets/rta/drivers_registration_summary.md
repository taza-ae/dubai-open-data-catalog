# Drivers Registration Summary

<p dir="rtl" lang="ar">ملخص تسجيل السائقين</p>

Monthly counts of valid, active driving licences by licence type, registration type, age group, nationality and gender.

| | |
|---|---|
| Publisher | Roads and Transport Authority |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | daily (as published: at source “Daily”; to the portal “Annually”) |
| Format stated | csv |
| Columns | 7 |
| Official page | [https://data.dubai/en/l/462986](https://data.dubai/en/l/462986) |
| API address | `https://apis.data.dubai/open/rta/rta_drivers_registration_summary-open-api` (needs a key from the portal) |
| Dataset key | `rta_drivers_registration_summary` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/roads-and-cars/rta_drivers_registration_summary-open` (now opens the portal's home page) |
| First published | 2021-05-16 |

**The publisher's description, first sentence:**

> This dataset provides monthly aggregated counts of valid and active driving licenses registered with the Roads and Transport Authority (RTA) in Dubai, segmented by license type, registration type, nationality, age group, and gender.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `date` | date |  | mix |  | date |
| 2 | `license_type` | nvarchar | 200 | mix |  | license_type |
| 3 | `age_group` | nvarchar | 50 | mix |  | age_group |
| 4 | `nationality` | nvarchar | 100 | mix |  | nationality |
| 5 | `gender` | nvarchar | 200 | mix |  | gender |
| 6 | `registration_type` | nvarchar | 100 | mix |  | registeration_type |
| 7 | `licenses_num` | numeric | 10 | mix |  | licenses_num |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
