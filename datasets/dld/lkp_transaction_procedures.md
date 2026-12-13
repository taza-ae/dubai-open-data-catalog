# Lookup Real Estate Transactions Procedures

<p dir="rtl" lang="ar">بيانات مرجعية لإجراءات المعاملات العقارية</p>

Lookup list of real estate transaction procedures, with procedure ID, transaction group such as sale or mortgage, pre-registration flag and Arabic and English names.

| | |
|---|---|
| Publisher | Dubai Land Department |
| Kind | dataset |
| Theme on the portal | Digital Society |
| Updated | when changed (as published: at source “On Demand”; to the portal “Monthly”) |
| Format stated | csv |
| Columns | 5 |
| Official page | [https://data.dubai/en/l/465618](https://data.dubai/en/l/465618) |
| API address | `https://apis.data.dubai/open/dld/dld_lkp_transaction_procedures-open-api` (needs a key from the portal) |
| Dataset key | `dld_lkp_transaction_procedures` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dld-transactions/dld_lkp_transaction_procedures-open` (now opens the portal's home page) |
| First published | 2025-04-03 |

**The publisher's description, first sentence:**

> This dataset provides lookup reference data for Dubai Land Department (DLD) real estate transaction procedures, including procedure codes, transaction group typessuch as sale, mortgage, and whether the procedure relates to pre-registration (off-plan) or existing properties, with names in Arabic and …

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `group_id` | numeric | 22 | english | primary | group type of transaction (sale, mortgage , others) |
| 2 | `procedure_id` | numeric | 22 | english | primary | the type code of the procedure |
| 3 | `is_pre_registration` | numeric | 22 | english |  | 1= off-plan property , 0=existing property |
| 4 | `name_ar` | nvarchar | 400 | english |  | the procedure's name in arabic. |
| 5 | `name_en` | nvarchar | 400 | english |  | the procedure's name in english. |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
