# Demolition Permits Issued by Dubai Municipality

<p dir="rtl" lang="ar">تصاريح الهدم الصادرة من بلدية دبي</p>

Record of demolition permits issued by Dubai Municipality, with permit and licence numbers, parcel ID, building type, demolition company, permit date and demolished area.

| | |
|---|---|
| Publisher | Dubai Municipality |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | real time (as published: at source “RealTime”; to the portal “Monthly”) |
| Format stated | csv |
| Columns | 8 |
| Official page | [https://data.dubai/en/l/462910](https://data.dubai/en/l/462910) |
| API address | `https://apis.data.dubai/open/dm/dm_dm_demolition_permits-open-api` (needs a key from the portal) |
| Dataset key | `dm_dm_demolition_permits` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dm-general/dm_dm_demolition_permits-open` (now opens the portal's home page) |
| First published | 2024-03-27 |

**The publisher's description, first sentence:**

> This dataset provides a record of demolition permits issued by Dubai Municipality, including permit and license numbers, parcel ID, building type, demolition company, permit date, demolition area, and the number of buildings to be demolished.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `building_type` | nvarchar | 100 | english | primary | building type |
| 2 | `demolition_company` | nvarchar | 300 | english | primary | demolition company |
| 3 | `license_no` | nvarchar | 50 | english | primary | license number |
| 4 | `parcel_id` | nvarchar | 50 | english | primary | parcel id |
| 5 | `permit_no` | nvarchar | 50 | english | primary | permit no |
| 6 | `permit_date` | date | 10 | english |  | permit date |
| 7 | `dem_area` | decimal | 6,3 | english |  | demolition area |
| 8 | `no_demolition_bld` | numeric | 5,2 | english |  | no of demolition bld |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
