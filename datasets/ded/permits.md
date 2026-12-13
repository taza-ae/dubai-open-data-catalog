# Business License Permits Record

<p dir="rtl" lang="ar">التصاريح المرتبطة بالرخص التجارية</p>

Record of temporary and permanent permits issued against business licence numbers, with permit type and subtype, issue, expiry and cancellation dates and bilingual descriptions.

| | |
|---|---|
| Publisher | Dubai Department of Economy and Tourism |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | weekly (as published: to the portal “Weekly”) |
| Format stated | N/A |
| Columns | 14 |
| Official page | [https://data.dubai/en/l/466829](https://data.dubai/en/l/466829) |
| API address | `https://apis.data.dubai/open/ded/ded_permits-open-api` (needs a key from the portal) |
| Dataset key | `ded_permits` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/ded-permits/ded_permits-open` (now opens the portal's home page) |
| First published | 2018-02-15 |

**The publisher's description, first sentence:**

> This dataset provides a record of temporary and permanent permits issued against business license numbers in Dubai, including permit types and subtypes, issue/expiry/cancellation dates, and bilingual permit descriptions.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `permit_number` | number | 38 | english | primary | permit number |
| 2 | `license_number` | number | 10 | english |  | license number |
| 3 | `permit_master_type_code` | number | 38 | english |  | permit category code |
| 4 | `permit_master_type_ar` | varchar2 | 200 | arabic |  | permit category description |
| 5 | `permit_master_type_en` | varchar2 | 200 | english |  | permit category description |
| 6 | `permit_subtype_code` | number | 38 | english |  | permit sub category code |
| 7 | `permit_subtype_ar` | varchar2 | 200 | arabic |  | permit sub category description |
| 8 | `permit_subtype_en` | varchar2 | 200 | english |  | permit sub category description |
| 9 | `issue_date` | date |  | english |  | issue date |
| 10 | `expiry_date` | date |  | english |  | expiry date |
| 11 | `cancel_date` | date |  | english |  | cancel date |
| 12 | `description_ar` | varchar2 | 4000 | arabic |  | permit description |
| 13 | `description_en` | varchar2 | 4000 | english |  | permit description |
| 14 | `advertisement_company_lice_no` | number | 10 | english |  | license number of the advertisement company |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
