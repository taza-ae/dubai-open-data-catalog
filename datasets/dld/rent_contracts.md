# Rent Contracts

<p dir="rtl" lang="ar">عقود الإيجار</p>

Detailed records of registered tenancy contracts, with contract dates and values, tenant type, property type and usage, area and project details, unit size and proximity to landmarks.

| | |
|---|---|
| Publisher | Dubai Land Department |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | daily (as published: at source “Daily”; to the portal “Annually”) |
| Format stated | csv |
| Columns | 40 |
| Official page | [https://data.dubai/en/l/468586](https://data.dubai/en/l/468586) |
| API address | `https://apis.data.dubai/open/dld/dld_rent_contracts-open-api` (needs a key from the portal) |
| Dataset key | `dld_rent_contracts` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dld-registration/dld_rent_contracts-open` (now opens the portal's home page) |
| First published | 2022-06-07 |

**The publisher's description, first sentence:**

> This dataset provides detailed records of tenancy (Ejari) rent contracts in Dubai, including contract dates and values, tenant type, property type/usage, area and project details, unit size, and proximity to key landmarks such as malls and metro stations.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `contract_id` | nvarchar | 100 | english | primary | contract unique id |
| 2 | `contract_reg_type_id` | numeric | 3 | english |  | registration type : 1 = new  , 2 = renew |
| 3 | `contract_reg_type_ar` | nvarchar | 50 | arabic |  | registration type (new or  renew) in arabic |
| 4 | `contract_reg_type_en` | nvarchar | 50 | english |  | registration type (new or  renew) |
| 5 | `contract_start_date` | date | 10 | english |  | actual start date of the contrac |
| 6 | `contract_end_date` | date | 10 | english |  | actual end date of the contract |
| 7 | `contract_amount` | numeric | 12,2 | english |  | contract amount in aed |
| 8 | `annual_amount` | numeric | 20,2 | english |  | calculated annual amount in case of not 12 month contract |
| 9 | `no_of_prop` | numeric | 4 | english |  | number of properties in the contract |
| 10 | `line_number` | numeric | 4 | english | primary | serial number of contract's properties |
| 11 | `is_free_hold` | numeric | 1 | english |  | is the property free hold ? 1= yes ,0 = no |
| 12 | `ejari_bus_property_type_id` | numeric | 10 | english |  | property type (0= land , 1 = building , 2 = unit ..etc) |
| 13 | `ejari_bus_property_type_ar` | nvarchar | 100 | arabic |  | property type name in arabic |
| 14 | `ejari_bus_property_type_en` | nvarchar | 100 | english |  | property type name in english |
| 15 | `ejari_property_type_id` | numeric | 10 | english |  | property sub type (e.g. in case of untis : shop , apartment, office ..etc) |
| 16 | `ejari_property_type_en` | nvarchar | 50 | english |  | property sub type name in english |
| 17 | `ejari_property_type_ar` | nvarchar | 50 | arabic |  | proeprty sub type name in arabic |
| 18 | `ejari_property_sub_type_id` | numeric | 10 | english |  | low level division on property's type id ( number of rooms ) |
| 19 | `ejari_property_sub_type_en` | nvarchar | 50 | english |  | low level division on property's type id ( number of rooms ) |
| 20 | `ejari_property_sub_type_ar` | nvarchar | 50 | arabic |  | low level division on property's type ( number of rooms ) in arabic |
| 21 | `property_usage_en` | nvarchar | 200 | english |  | property use based zoning authority's regulations (residential  , commercial , industrial .. etc) |
| 22 | `property_usage_ar` | nvarchar | 200 | arabic |  | property use based zoning authority's regulations (residential  , commercial , industrial .. etc) in arabic |
| 23 | `project_number` | numeric | 38 | english |  | developer's project number |
| 24 | `project_name_ar` | nvarchar | 200 | arabic |  | developer's project arabic name |
| 25 | `project_name_en` | nvarchar | 200 | english |  | developer's project english name |
| 26 | `master_project_ar` | nvarchar | 250 | arabic |  | master developer name in arabic |
| 27 | `master_project_en` | nvarchar | 250 | english |  | master developer name in english |
| 28 | `area_id` | numeric | 10 | english |  | area (community) id |
| 29 | `area_name_ar` | nvarchar | 200 | english |  | community name in english  as per dubai municipality |
| 30 | `area_name_en` | nvarchar | 200 | arabic |  | community name inarabic  as per dubai municipality |
| 31 | `actual_area` | numeric | 20,2 | english |  | property current area (size) |
| 32 | `nearest_landmark_ar` | nvarchar | 200 | arabic |  | the nearest landmark to the property of the transaction in arabic |
| 33 | `nearest_landmark_en` | nvarchar | 200 | english |  | the nearest landmark to the property of the transaction in engish |
| 34 | `nearest_metro_ar` | nvarchar | 200 | arabic |  | the nearest metro station to the property of the transaction in arabic |
| 35 | `nearest_metro_en` | nvarchar | 200 | english |  | the nearest metro station to the property of the transaction in arabic |
| 36 | `nearest_mall_ar` | nvarchar | 200 | arabic |  | the nearest mall to the property of the transaction in english |
| 37 | `nearest_mall_en` | nvarchar | 200 | english |  | the nearest mall to the property of the transaction in english |
| 38 | `tenant_type_id` | numeric | 2 | english |  | tenant type (1= person , 2 = company/authority) |
| 39 | `tenant_type_ar` | nvarchar | 50 | arabic |  | tenant type in arabic |
| 40 | `tenant_type_en` | nvarchar | 50 | english |  | tenant type in english |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
