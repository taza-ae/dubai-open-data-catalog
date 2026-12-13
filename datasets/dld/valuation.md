# Property Valuation Records

<p dir="rtl" lang="ar">سجلات تقييم العقارات</p>

Property valuation records, with valuation year and procedure details, area identifiers and names, property type and subtype, areas and value fields such as actual worth.

| | |
|---|---|
| Publisher | Dubai Land Department |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | daily (as published: at source “Daily”; to the portal “Annually”) |
| Format stated | csv |
| Columns | 20 |
| Official page | [https://data.dubai/en/l/470325](https://data.dubai/en/l/470325) |
| API address | `https://apis.data.dubai/open/dld/dld_valuation-open-api` (needs a key from the portal) |
| Dataset key | `dld_valuation` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dld-valuations/dld_valuation-open` (now opens the portal's home page) |
| First published | 2018-02-16 |

**The publisher's description, first sentence:**

> This dataset provides property valuation records, including valuation year and procedure details, area identifiers and names, property type and sub-type, areas (actual/procedure), and value fields such as actual worth and total value.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `procedure_id` | number | 3 | english |  | number generated through the system |
| 2 | `procedure_name_ar` | nvarchar2 | 100 | arabic |  | procedure_name_ar |
| 3 | `procedure_name_en` | nvarchar2 | 100 | english |  | procedure_name_en |
| 4 | `procedure_year` | number | 4 | english |  | procedure_year |
| 5 | `procedure_number` | number | 10 | english |  | procedure_number |
| 6 | `instance_date` | timestamp |  | english |  | instance_date |
| 7 | `actual_worth` | number | 18,2 | english |  | actual_worth |
| 8 | `row_status_code` | nvarchar2 | 100 | english |  | row_status_code |
| 9 | `procedure_area` | number | 18,2 | english |  | procedure_area |
| 10 | `property_type_id` | number | 4 | english |  | property_type_id |
| 11 | `property_type_ar` | nvarchar2 | 50 | arabic |  | property_type_ar |
| 12 | `property_type_en` | nvarchar2 | 50 | english |  | property_type_en |
| 13 | `property_sub_type_id` | number | 4 | english |  | property_sub_type_id |
| 14 | `property_sub_type_ar` | nvarchar2 | 50 | arabic |  | property_sub_type_ar |
| 15 | `property_sub_type_en` | nvarchar2 | 50 | english |  | property_sub_type_en |
| 16 | `area_id` | number | 10 | english |  | number generated through the system |
| 17 | `area_name_ar` | nvarchar2 | 200 | arabic |  | area_name_ar |
| 18 | `area_name_en` | nvarchar2 | 200 | english |  | area_name_en |
| 19 | `actual_area` | number | 18,2 | english |  | actual_area |
| 20 | `property_total_value` | number | 18,2 | english |  | property_total_value |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
