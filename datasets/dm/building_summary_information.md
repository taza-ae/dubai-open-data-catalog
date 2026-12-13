# Buildings Summary Information

<p dir="rtl" lang="ar">ملخص معلومات المباني</p>

One row per building, with its community and parcel, type and usage, floors, height, areas, parking and lifts, and permit, completion and demolition dates.

| | |
|---|---|
| Publisher | Dubai Municipality |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | daily (as published: at source “Daily”; to the portal “Monthly”) |
| Format stated | NA |
| Columns | 37 |
| Official page | [https://data.dubai/en/l/459523](https://data.dubai/en/l/459523) |
| API address | `https://apis.data.dubai/open/dm/dm_building_summary_information-open-api` (needs a key from the portal) |
| Dataset key | `dm_building_summary_information` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dm-registration/dm_building_summary_information-open` (now opens the portal's home page) |
| First published | 2019-07-30 |

**The publisher's description, first sentence:**

> This dataset provides building-level summary information for buildings in Dubai, including location by community and parcel, building type and usage, floors and height, areas, parking and lifts, and key permit/completion/demolition/cancellation dates.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `building_id` | number | 19 | english | primary | primary key of the data set |
| 2 | `parcel_id` | number | 19 | english |  | represents the parcel id in which the building resides |
| 3 | `community_name_english` | text | 100 | mix |  | represents the community in which the parcel resides |
| 4 | `community_name_arabic` | text | 100 | mix |  | represents the community in arabic which the parcel resides |
| 5 | `no_of_buildings_on_plot` | number | 22 | english |  | no of buildings in the plot id |
| 6 | `building_serial_no` | text | 100 | english |  | unique serial no of the building within the plot |
| 7 | `building_permitted_date` | date |  | mix |  | date by which the building is permitted |
| 8 | `building_type_english` | text | 100 | english |  | type of the building - english |
| 9 | `building_type_arabic` | text | 100 | arabic |  | type of the building - english |
| 10 | `typical_floors_count` | number | 19 | english |  | no of typical floors on the building |
| 11 | `building_floor_height` | text | 4000 | english |  | building height representation in the form of flolors/count in the building |
| 12 | `building_height` | number | 22 | english |  | building height in meters |
| 13 | `building_total_area` | number | 22 | english |  | total built up area of the building |
| 14 | `facilities_circulation_area` | number | 22 | english |  | total area that are used for facilities and circulation (non usages area) |
| 15 | `is_green_building` | text | 10 | mix |  | is the building follows green building specificaions yes/no |
| 16 | `building_usages_english` | text | 1000 | english |  | building usages description - english |
| 17 | `building_usages_arabic` | text | 1000 | arabic |  | building usages description - arabic |
| 18 | `plot_area` | number | 22 | english |  | total parcel area |
| 19 | `building_completion_date` | date |  | english |  | date by which building occupancy certificate is issued |
| 20 | `building_status_english` | text | 100 | mix |  | status of the building - english |
| 21 | `building_status_arabic` | text | 100 | mix |  | status of the building - arabic |
| 22 | `air_conditioned_area` | number | 22 | english |  | total area of the building which are covered by ac |
| 23 | `no_of_lifts` | number | 22 | english |  | no of lifts provided in the building |
| 24 | `electrical_load_for_ac` | number | 22 | english |  | electrical load for ac (kw) |
| 25 | `soil_barring_capacity` | text | 500 | english |  | soil barring capacity (kn/m2) |
| 26 | `ac_unit_type` | text | 500 | mix |  | ac unit type used in the building |
| 27 | `thermal_load_for_ac` | number | 22 | english |  | thermal load for ac (kw) |
| 28 | `building_ownership_type` | text | 100 | mix |  | building ownership |
| 29 | `building_construction_year` | number | 22 | english |  | building_construction_year |
| 30 | `project_no` | number | 22 | english |  | project number |
| 31 | `permit_no` | text | 20 | english |  | permit number under which the building is permitted for construction |
| 32 | `indoor_car_parking` | number | 22 | english |  | no of indoor car parking provided in the building |
| 33 | `outdoor_car_parking` | number | 22 | english |  | no of outdoor car parking provided in the building |
| 34 | `outdoor_bus_parking` | number | 22 | english |  | no of outdoor bus parking provided in the building |
| 35 | `community_no` | number | 22 | english |  | community no |
| 36 | `building_demolition_date` | date |  | english |  | data of project completion for the full demolition application for the building card |
| 37 | `building_cancellation_date` | date |  | english |  | data by which the building card was cancelled |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
