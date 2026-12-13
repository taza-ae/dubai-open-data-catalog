# Real Estate Transactions

<p dir="rtl" lang="ar">معاملات التصرفات العقارية</p>

Detailed records of real estate transactions, with transaction type and group, registration date, property characteristics, location and community details, and value and price indicators.

| | |
|---|---|
| Publisher | Dubai Land Department |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | daily (as published: at source “Daily”; to the portal “Annually”) |
| Format stated | csv |
| Columns | 46 |
| Official page | [https://data.dubai/en/l/470061](https://data.dubai/en/l/470061) |
| API address | `https://apis.data.dubai/open/dld/dld_transactions-open-api` (needs a key from the portal) |
| Dataset key | `dld_transactions` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dld-transactions/dld_transactions-open` (now opens the portal's home page) |
| First published | 2022-04-06 |

**The publisher's description, first sentence:**

> This dataset provides detailed records of real-estate transactions in Dubai, including transaction type and group (e.g., sales, mortgages), registration date, property characteristics, location/community details, and value and price indicators.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `transaction_id` | nvarchar | 100 | english | primary | a unique id of the transaction |
| 2 | `procedure_id` | numeric | 3 | english |  | number generated through the system |
| 3 | `trans_group_id` | numeric | 3 | english |  | the unique id of transaction group |
| 4 | `trans_group_ar` | nvarchar | 200 | arabic |  | high level group type of the transaction (sales , mortgages , gifts) |
| 5 | `trans_group_en` | nvarchar | 200 | english |  | high level group type of the transaction (sales , mortgages , gifts) in arabic |
| 6 | `procedure_name_ar` | nvarchar | 200 | arabic |  | sub type of the transaction (pre-registration sale , delayed sale , update mortgage , release mortgage ..etc) in arabic |
| 7 | `procedure_name_en` | nvarchar | 200 | english |  | sub type of the transaction (pre-registration sale , delayed sale , update mortgage , release mortgage ..etc) |
| 8 | `instance_date` | date | 10 | english |  | transaction registration data |
| 9 | `property_type_id` | numeric | 4 | english |  | number generated through the system |
| 10 | `property_type_ar` | nvarchar | 50 | arabic |  | main type of the property (land , building , villa or unit) in arabic |
| 11 | `property_type_en` | nvarchar | 50 | english |  | main type of the property (land , building , villa or unit) |
| 12 | `property_sub_type_id` | numeric | 10 | english |  | property_sub_type_id |
| 13 | `property_sub_type_ar` | nvarchar | 100 | arabic |  | sub type of the property (ex. for units : apartment , shop , office ..etc) in arabic |
| 14 | `property_sub_type_en` | nvarchar | 100 | english |  | sub type of the property (ex. for units : apartment , shop , office ..etc) |
| 15 | `property_usage_ar` | nvarchar | 100 | arabic |  | property use based zoning authority's regulations (residential  , commercial , industrial .. etc) in arabic |
| 16 | `property_usage_en` | nvarchar | 100 | english |  | property use based zoning authority's regulations (residential  , commercial , industrial .. etc) |
| 17 | `reg_type_id` | numeric | 1 | english |  | type of registration (off-plan or existing properties) |
| 18 | `reg_type_ar` | nvarchar | 100 | arabic |  | type of registration (off-plan or existing properties)  in arabic |
| 19 | `reg_type_en` | nvarchar | 100 | english |  | type of registration (off-plan or existing properties) |
| 20 | `area_id` | numeric | 10 | english |  | area (community) id |
| 21 | `area_name_ar` | nvarchar | 200 | arabic |  | community name in arabic as per dubai municipality |
| 22 | `area_name_en` | nvarchar | 200 | english |  | community name in english  as per dubai municipality |
| 23 | `building_name_ar` | nvarchar | 200 | arabic |  | building name in arabic a given by the developer (not nessesarly to similar to common name) |
| 24 | `building_name_en` | nvarchar | 200 | english |  | building name in english given by the developer (not nessesarly to similar to common name) |
| 25 | `project_number` | numeric | 30 | english |  | developer's project number |
| 26 | `project_name_ar` | nvarchar | 200 | arabic |  | developer's project arabic name |
| 27 | `project_name_en` | nvarchar | 200 | english |  | developer's project english name |
| 28 | `master_project_en` | nvarchar | 200 | english |  | master developer name in arabic |
| 29 | `master_project_ar` | nvarchar | 200 | arabic |  | master developer name in english |
| 30 | `nearest_landmark_ar` | nvarchar | 200 | arabic |  | the nearest landmark to the property of the transaction in arabic |
| 31 | `nearest_landmark_en` | nvarchar | 200 | english |  | the nearest landmark to the property of the transaction in english |
| 32 | `nearest_metro_ar` | nvarchar | 200 | arabic |  | the nearest metro station to the property of the transaction in arabic |
| 33 | `nearest_metro_en` | nvarchar | 201 | english |  | the nearest metro station to the property of the transaction in english |
| 34 | `nearest_mall_ar` | nvarchar | 202 | arabic |  | the nearest mall to the property of the transaction in arabic |
| 35 | `nearest_mall_en` | nvarchar | 203 | english |  | the nearest mall to the property of the transaction in english |
| 36 | `rooms_ar` | nvarchar | 200 | arabic |  | number of rooms in arabic |
| 37 | `rooms_en` | nvarchar | 200 | english |  | number of room in english |
| 38 | `has_parking` | numeric | 1 | english |  | does the unit has a parking ? (0=no, 1=yes) |
| 39 | `procedure_area` | numeric | 18,2 | english |  | the area (size) in suare meter on which the transaction was carried out |
| 40 | `actual_worth` | numeric | 20,2 | english |  | property price in the transaction |
| 41 | `meter_sale_price` | numeric | 18,2 | english |  | meter price in the transaction |
| 42 | `rent_value` | numeric | 20,2 | english |  | the mortgage value in lease to own procedures |
| 43 | `meter_rent_price` | numeric | 20,2 | english |  | the mortgage price per meter in lease to own procedures |
| 44 | `no_of_parties_role_1` | numeric | 3 | english |  | number of transaction's parties with first role (seller , mortgagor .. etc ) |
| 45 | `no_of_parties_role_2` | numeric | 3 | english |  | number of transaction's parties of second role (buyer , mortgagee .. etc ) |
| 46 | `no_of_parties_role_3` | numeric | 3 | english |  | number of transaction's parties of third role (lessee , usufrutor .. etc ) |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
