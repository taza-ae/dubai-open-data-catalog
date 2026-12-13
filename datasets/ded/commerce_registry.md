# Commerce Registry Details

<p dir="rtl" lang="ar">تفاصيل السجل التجاري</p>

Master records of companies in the commerce registry, with register serial number, Arabic and English names, legal type, nationality, licence and commerce numbers and capital details.

| | |
|---|---|
| Publisher | Dubai Department of Economy and Tourism |
| Kind | dataset |
| Theme on the portal | Digital Society |
| Updated | weekly (as published: to the portal “Weekly”) |
| Format stated | N/A |
| Columns | 19 |
| Official page | [https://data.dubai/en/l/460521](https://data.dubai/en/l/460521) |
| API address | `https://apis.data.dubai/open/ded/ded_commerce_registry-open-api` (needs a key from the portal) |
| Dataset key | `ded_commerce_registry` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/ded-registration/ded_commerce_registry-open` (now opens the portal's home page) |
| First published | 2018-02-15 |

**The publisher's description, first sentence:**

> A centralized commerce registry of company master records in Dubai, including register serial number, company names (Arabic/English), legal type, nationality, registry type, license and commerce numbers, capital details, and key dates (issue, expiry, cancellation).

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `register_serial_number` | number | 10 | english | primary | commercial register number |
| 2 | `commerce_number` | number | 10 | english |  | commerce number (issued by ded for commercial licenses) |
| 3 | `company_name_ar` | varchar2 | 120 | arabic |  | company name (for group of companies) |
| 4 | `company_name_en` | varchar2 | 120 | english |  | company name (for group of companies) |
| 5 | `main_license_number` | number | 10 | english |  | main license number |
| 6 | `commerce_register_type_code` | char | 1 | english |  | commerce registry type code |
| 7 | `commerce_register_type_desc_ar` | varchar2 | 30 | english |  | commerce registry type |
| 8 | `commerce_register_type_desc_en` | varchar2 | 40 | english |  | commerce registry type |
| 9 | `legal_type_code` | number | 2 | english |  | legal type code |
| 10 | `legal_type_desc_ar` | varchar2 | 100 | arabic |  | legal type description (e.g. sole establishment, llc etc..) |
| 11 | `legal_type_desc_en` | varchar2 | 100 | english |  | legal type description (e.g. sole establishment, llc etc..) |
| 12 | `nationality_code` | number | 4 | english |  | nationality code |
| 13 | `nationality_desc_ar` | varchar2 | 30 | arabic |  | nationality of the company (useful for branch of foreign companies in dubai) |
| 14 | `nationality_desc_en` | varchar2 | 30 | english |  | nationality of the company (useful for branch of foreign companies in dubai) |
| 15 | `issue_date` | date |  | english |  | issue date of commerce registry |
| 16 | `expiry_date` | date |  | english |  | expiry date of commerce registry |
| 17 | `cancel_date` | date |  | english |  | cancel date of commerce registry |
| 18 | `paid_up_capital` | number | 20 | english |  | paid up capital |
| 19 | `nominated_capital` | number | 20 | english |  | nominated capital |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
