# Building and Property Project Records

<p dir="rtl" lang="ar">سجلات مشاريع المباني والعقارات</p>

Records of building and property projects registered with the Dubai Land Department, with project and master project names, land and property types, status, location, floors and rooms.

| | |
|---|---|
| Publisher | Dubai Land Department |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | yearly (as published: at source “Others”; to the portal “Annually”) |
| Format stated | csv |
| Columns | 45 |
| Official page | [https://data.dubai/en/l/459613](https://data.dubai/en/l/459613) |
| API address | `https://apis.data.dubai/open/dld/dld_buildings-open-api` (needs a key from the portal) |
| Dataset key | `dld_buildings` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dld-registration/dld_buildings-open` (now opens the portal's home page) |
| First published | 2018-02-16 |

**The publisher's description, first sentence:**

> This dataset provides building and property project records registered with the Dubai Land Department (DLD), including project and master project identifiers and names, land and property types, registration status, location (area/zone/parcel), and key attributes such as built-up area, levels, rooms, …

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `property_id` | number | 10 | english |  | number generated through the system |
| 2 | `area_id` | number | 10 | english |  | number generated through the system |
| 3 | `zone_id` | number | 32 | english |  | zone_id |
| 4 | `area_name_ar` | nvarchar2 | 200 | arabic |  | area_name_ar |
| 5 | `area_name_en` | nvarchar2 | 200 | english |  | area_name_en |
| 6 | `land_number` | nvarchar2 | 100 | english |  | land_number |
| 7 | `land_sub_number` | number | 10 | english |  | land_sub_number |
| 8 | `building_number` | nvarchar2 | 100 | english |  | building_number |
| 9 | `common_area` | number | 20,4 | english |  | common_area |
| 10 | `actual_common_area` | number | 20 | english |  | actual_common_area |
| 11 | `floors` | nvarchar2 | 40 | english |  | floor |
| 12 | `rooms` | number | 10 | english |  | rooms |
| 13 | `rooms_ar` | varchar2 | 60 | arabic |  | rooms_ar |
| 14 | `rooms_en` | varchar2 | 60 | english |  | rooms_en |
| 15 | `car_parks` | number | 10 | english |  | car_parks |
| 16 | `built_up_area` | number | 10,2 | english |  | built_up_area |
| 17 | `bld_levels` | number | 10 | english |  | levels |
| 18 | `shops` | number | 10 | english |  | shops |
| 19 | `flats` | number | 10 | english |  | flats |
| 20 | `offices` | number | 10 | english |  | offices |
| 21 | `swimming_pools` | number | 32 | english |  | swimming_pools |
| 22 | `elevators` | number | 32 | english |  | elevators |
| 23 | `actual_area` | number | 18,2 | english |  | actual_area |
| 24 | `property_type_id` | number | 32 | english |  | number generated through the system |
| 25 | `property_type_ar` | nvarchar2 | 50 | arabic |  | property_type_ar |
| 26 | `property_type_en` | nvarchar2 | 50 | english |  | property_type_en |
| 27 | `property_sub_type_id` | number | 32 | english |  | number generated through the system |
| 28 | `property_sub_type_ar` | nvarchar2 | 50 | arabic |  | property_sub_type_ar |
| 29 | `property_sub_type_en` | nvarchar2 | 50 | english |  | property_sub_type_en |
| 30 | `parent_property_id` | number | 10 | english |  | number generated through the system |
| 31 | `creation_date` | date |  | english |  | creation_date |
| 32 | `parcel_id` | number | 20 | english |  | parcel_id |
| 33 | `is_free_hold` | number | 16 | english |  | is_free_hold |
| 34 | `is_lease_hold` | number | 16 | english |  | is_lease_hold |
| 35 | `is_registered` | number | 20 | english |  | is_registered |
| 36 | `pre_registration_number` | nvarchar2 | 100 | english |  | pre_registration_number |
| 37 | `master_project_id` | number | 10 | english |  | number generated through the system |
| 38 | `master_project_en` | nvarchar2 | 250 | english |  | master_project_en |
| 39 | `master_project_ar` | nvarchar2 | 250 | arabic |  | master_project_ar |
| 40 | `project_id` | number | 10 | english |  | project_id |
| 41 | `project_name_ar` | varchar2 | 200 | arabic |  | project_name_ar |
| 42 | `project_name_en` | varchar2 | 200 | english |  | project_name_en |
| 43 | `land_type_id` | number | 32 | english |  | number generated through the system |
| 44 | `land_type_ar` | varchar2 | 50 | arabic |  | land_type_ar |
| 45 | `land_type_en` | varchar2 | 50 | english |  | land_type_en |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
