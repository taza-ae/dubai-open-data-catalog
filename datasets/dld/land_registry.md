# Land Registry

<p dir="rtl" lang="ar">سجل الأراضي المسجلة</p>

Land registry listing kept by the Dubai Land Department, with property ID, area and zone, land number, actual area, property type and project details.

| | |
|---|---|
| Publisher | Dubai Land Department |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | when changed (as published: at source “Upon transaction”; to the portal “Daily”) |
| Format stated | N/A |
| Columns | 31 |
| Official page | [https://data.dubai/en/l/465348](https://data.dubai/en/l/465348) |
| API address | `https://apis.data.dubai/open/dld/dld_land_registry-open-api` (needs a key from the portal) |
| Dataset key | `dld_land_registry` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dld-registration/dld_land_registry-open` (now opens the portal's home page) |
| First published | 2018-02-16 |

**The publisher's description, first sentence:**

> This dataset provides a land registry listing maintained by the Dubai Land Department (DLD), covering registered land records in Dubai with identifiers and key attributes such as project and master project details, area and zone names, land numbers, land use …

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `property_id` | number | 10 | english |  | number generated through the system |
| 2 | `area_id` | number | 10 | english |  | number generated through the system |
| 3 | `zone_id` | number | 4 | english |  | number generated through the system |
| 4 | `area_name_ar` | nvarchar2 | 200 | arabic |  | name of the area on which the project in arabic |
| 5 | `area_name_en` | nvarchar2 | 200 | english |  | name of the area on which the project in english |
| 6 | `land_number` | nvarchar2 | 100 | english |  | number generated through the system |
| 7 | `land_sub_number` | number | 20 | english |  | number generated through the system |
| 8 | `actual_area` | number | 18,2 | english |  | area size - by dubai municipality |
| 9 | `property_type_id` | number | 4 | english |  | number generated through the system |
| 10 | `property_type_ar` | nvarchar2 | 50 | arabic |  | type of property was built on the land in arabic |
| 11 | `property_type_en` | nvarchar2 | 50 | english |  | type of property was built on the land in english |
| 12 | `property_sub_type_id` | number | 4 | english |  | number generated through the system |
| 13 | `property_sub_type_ar` | nvarchar2 | 50 | arabic |  | property_sub_type_ar |
| 14 | `property_sub_type_en` | nvarchar2 | 50 | english |  | property_sub_type_en |
| 15 | `munc_zip_code` | varchar2 | 3 | english |  | munc_zip_code |
| 16 | `munc_number` | nvarchar2 | 10 | english |  | is a number that is given by the dubai municipality |
| 17 | `parcel_id` | number | 20 | english |  | parcel_id |
| 18 | `is_free_hold` | number | 1 | english |  | is it in the list of lands which allows foreigners to own? (0 no or 1 yes) |
| 19 | `is_registered` | number | 20 | english |  | flag |
| 20 | `pre_registration_number` | nvarchar2 | 100 | english |  | pre_registration_number |
| 21 | `separated_from` | number | 10 | english | foreign | number of land which it was separated from |
| 22 | `separated_reference` | number | 10 | english | foreign | number generated through the system while separation |
| 23 | `project_id` | number | 10 | english |  | number generated through the system |
| 24 | `project_name_ar` | varchar2 | 200 | arabic |  | name by developer in arabic |
| 25 | `project_name_en` | varchar2 | 200 | english |  | name by developer in english |
| 26 | `master_project_id` | number | 10 | english |  | number generated through the system |
| 27 | `master_project_en` | nvarchar2 | 250 | english |  | master_project_en |
| 28 | `master_project_ar` | nvarchar2 | 250 | arabic |  | master_project_ar |
| 29 | `land_type_id` | number | 4 | english |  | number generated through the system |
| 30 | `land_type_ar` | varchar2 | 50 | arabic |  | the purpose of land use in arabic |
| 31 | `land_type_en` | varchar2 | 50 | english |  | the purpose of land use in english |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
