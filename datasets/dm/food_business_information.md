# Food Business Information

<p dir="rtl" lang="ar">معلومات عن منشآت الأعمال الغذائية</p>

Licensed food businesses in Dubai, with licence number, licensing agency, GPS location, business activity, number of employees and cuisine.

| | |
|---|---|
| Publisher | Dubai Municipality |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | real time (as published: at source “RealTime”; to the portal “Monthly”) |
| Format stated | csv |
| Columns | 6 |
| Official page | [https://data.dubai/en/l/464104](https://data.dubai/en/l/464104) |
| API address | `https://apis.data.dubai/open/dm/dm_food_business_information-open-api` (needs a key from the portal) |
| Dataset key | `dm_food_business_information` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dm-inspections/dm_food_business_information-open` (now opens the portal's home page) |
| First published | 2021-08-16 |

**The publisher's description, first sentence:**

> This dataset provides licensed food business information in Dubai including license number, licensing agency, Global Positioning System (GPS) location, business activity type, number of employees, and cuisine category.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `license_no` | nvarchar | 50 | english |  | license number |
| 2 | `licensing_agency` | nvarchar | 250 | english |  | licensing agency |
| 3 | `location_gps` | nvarchar | 250 | english |  | location with gps coordinates |
| 4 | `business_activities` | nvarchar | 200 | english |  | business activities (based on processes) |
| 5 | `number_of_employees` | numeric | 22 | english |  | number of employees |
| 6 | `cuisine_name` | nvarchar | 200 | english |  | cuisine name |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
