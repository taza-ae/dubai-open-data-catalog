# Sand Shifting Application Details

<p dir="rtl" lang="ar">تفاصيل طلبات نقل الرمال</p>

Records of sand shifting service applications, with application identifiers, request type, total sand quantity, source location type and flags for coastal shifting and municipality projects.

| | |
|---|---|
| Publisher | Dubai Municipality |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | real time (as published: at source “RealTime”; to the portal “OnDemand”) |
| Format stated | csv |
| Columns | 13 |
| Official page | [https://data.dubai/en/l/468902](https://data.dubai/en/l/468902) |
| API address | `https://apis.data.dubai/open/dm/dm_sand_shifting_application_details-open-api` (needs a key from the portal) |
| Dataset key | `dm_sand_shifting_application_details` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dm-inspections/dm_sand_shifting_application_details-open` (now opens the portal's home page) |
| First published | 2021-01-27 |

**The publisher's description, first sentence:**

> This dataset provides detailed records of sand shifting service applications managed by Dubai Municipality, including application identifiers, request type (sand transfer/supply), total sand quantity, source location type, and indicators such as coastal shifting and Dubai Municipality project status.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `sandshift_app_id` | numeric | 22,0 | english | primary | unique id |
| 2 | `application_id` | numeric | 22,0 | english |  | application reference id |
| 3 | `application_no` | varchar2 | 20 | english |  | application number |
| 4 | `is_coastal` | varchar2 | 20 | english |  | is sand is shifted from coastal area |
| 5 | `is_dm_project` | varchar2 | 20 | english |  | if the source location is dm project site with permit |
| 6 | `source_location_type_en` | string | 500 | english |  | the type of location of source i.e. no parcel, dm parcel, other authority plot |
| 7 | `source_location_type_ar` | string | 500 | arabic |  | the type of location of source i.e. no parcel, dm parcel, other authority plot |
| 8 | `oth_auth_plot_no` | varchar2 | 12 | english |  | plot number in case of other authority |
| 9 | `oth_auth_permit_no` | nvarchar | 255 | english |  | permit number in case of other authority |
| 10 | `request_type_en` | string | 500 | english |  | type of request i.e. sand transfer or sand supply |
| 11 | `request_type_ar` | string | 500 | arabic |  | type of request i.e. sand transfer or sand supply |
| 12 | `total_sand_qty` | numeric | 22,0 | english |  | total sand quanitty to be shifted |
| 13 | `last_update_date` | date | 10 | english |  | last update date |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
