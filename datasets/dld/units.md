# Registered Freehold Real Estate Units

<p dir="rtl" lang="ar">وحدات التملك الحر المسجلة</p>

Records of registered freehold real estate units, with project details, land type, property type and subtype, area and zone, unit identifiers, floor, rooms and area measurements.

| | |
|---|---|
| Publisher | Dubai Land Department |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | yearly (as published: at source “Others”; to the portal “Annually”) |
| Format stated | csv |
| Columns | 46 |
| Official page | [https://data.dubai/en/l/470193](https://data.dubai/en/l/470193) |
| API address | `https://apis.data.dubai/open/dld/dld_units-open-api` (needs a key from the portal) |
| Dataset key | `dld_units` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dld-registration/dld_units-open` (now opens the portal's home page) |
| First published | 2018-02-16 |

**The publisher's description, first sentence:**

> This dataset provides detailed records of freehold real estate units registered in Dubai, including project and master project information, land type, property type/subtype, areas and zones, unit identifiers, floor, rooms, and area measurements.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `property_id` | number | 10 | english |  | number generated through the system |
| 2 | `area_id` | number | 10 | english |  | number generated through the system |
| 3 | `zone_id` | number | 32 | english |  | number generated through the system |
| 4 | `area_name_ar` | nvarchar2 | 200 | arabic |  | area_name_ar |
| 5 | `area_name_en` | nvarchar2 | 200 | english |  | area_name_en |
| 6 | `land_number` | nvarchar2 | 100 | english |  | land_number |
| 7 | `land_sub_number` | number | 20 | english |  | land_sub_number |
| 8 | `building_number` | nvarchar2 | 100 | english |  | building_number |
| 9 | `unit_number` | nvarchar2 | 100 | english |  | unit_number |
| 10 | `unit_balcony_area` | number | 10,2 | english |  | unit_balcony_area |
| 11 | `unit_parking_number` | nvarchar2 | 1000 | english |  | unit_parking_number |
| 12 | `parking_allocation_type` | number | 20 | english |  | parking_type_id |
| 13 | `parking_allocation_type_ar` | varchar2 | 100 | arabic |  | parking_type_ar |
| 14 | `parking_allocation_type_en` | varchar2 | 100 | english |  | parking_type_en |
| 15 | `common_area` | number | 20,4 | english |  | common_area |
| 16 | `actual_common_area` | number | 20 | english |  | actual_common_area |
| 17 | `floor` | nvarchar2 | 40 | english |  | floor |
| 18 | `rooms` | number | 10 | english |  | rooms |
| 19 | `rooms_ar` | varchar2 | 60 | arabic |  | rooms_ar |
| 20 | `rooms_en` | varchar2 | 60 | english |  | rooms_en |
| 21 | `actual_area` | number | 18,2 | english |  | actual_area |
| 22 | `property_type_id` | number | 32 | english |  | number generated through the system |
| 23 | `property_type_ar` | nvarchar2 | 50 | arabic |  | property_type_ar |
| 24 | `property_type_en` | nvarchar2 | 50 | english |  | property_type_en |
| 25 | `property_sub_type_id` | number | 32 | english |  | number generated through the system |
| 26 | `property_sub_type_ar` | nvarchar2 | 50 | arabic |  | property_sub_type_ar |
| 27 | `property_sub_type_en` | nvarchar2 | 50 | english |  | property_sub_type_en |
| 28 | `parent_property_id` | number | 10 | english |  | number generated through the system |
| 29 | `grandparent_property_id` | number | 10 | english |  | number generated through the system |
| 30 | `creation_date` | timestamp | 6 | english |  | creation_date |
| 31 | `munc_zip_code` | varchar2 | 3 | english |  | munc_zip_code |
| 32 | `munc_number` | nvarchar2 | 10 | english |  | munc_number |
| 33 | `parcel_id` | number | 20 | english |  | parcel_id |
| 34 | `is_free_hold` | number | 16 | english |  | is_free_hold |
| 35 | `is_lease_hold` | number | 16 | english |  | is_lease_hold |
| 36 | `is_registered` | number | 20 | english |  | is_registered |
| 37 | `pre_registration_number` | nvarchar2 | 100 | english |  | pre_registration_number |
| 38 | `master_project_id` | number | 10 | english |  | number generated through the system |
| 39 | `master_project_en` | nvarchar2 | 250 | english |  | master_project_en |
| 40 | `master_project_ar` | nvarchar2 | 250 | arabic |  | master_project_ar |
| 41 | `project_id` | number | 10 | english |  | project_id |
| 42 | `project_name_ar` | varchar2 | 200 | arabic |  | project_name_ar |
| 43 | `project_name_en` | varchar2 | 200 | english |  | project_name_en |
| 44 | `land_type_id` | number | 10 | english |  | number generated through the system |
| 45 | `land_type_ar` | varchar2 | 50 | arabic |  | land_type_ar |
| 46 | `land_type_en` | varchar2 | 50 | english |  | land_type_en |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
