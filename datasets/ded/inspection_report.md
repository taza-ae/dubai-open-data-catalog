# Businesses Inspection Reports

<p dir="rtl" lang="ar">تقارير الزيارات التفتيشية</p>

Records of business inspection reports, with report serial, inspector code, inspection type, licence number and result such as compliant or offence.

| | |
|---|---|
| Publisher | Dubai Department of Economy and Tourism |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | weekly (as published: to the portal “Weekly”) |
| Format stated | N/A |
| Columns | 17 |
| Official page | [https://data.dubai/en/l/465286](https://data.dubai/en/l/465286) |
| API address | `https://apis.data.dubai/open/ded/ded_inspection_report-open-api` (needs a key from the portal) |
| Dataset key | `ded_inspection_report` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/ded-inspections/ded_inspection_report-open` (now opens the portal's home page) |
| First published | 2018-02-15 |

**The publisher's description, first sentence:**

> This dataset provides records of inspection reports conducted in Dubai, including report dates, inspection types and reasons, results (compliant/offense), status, and related identifiers such as license number, inspector code, and report serial.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `inspection_report_serial` | number | 10 | english | primary | inspection report number |
| 2 | `inspector_code` | number | 10 | english |  | inspector id |
| 3 | `inspection_type_code` | number | 2 | english | primary | inspection type code |
| 4 | `inspection_type_ar` | varchar2 | 40 | arabic |  | inspection type |
| 5 | `inspection_type_en` | varchar2 | 40 | english |  | inspection type |
| 6 | `license_no` | number | 10 | english |  | license number |
| 7 | `inspection_result_code` | number | 2 | english |  | inspection result code |
| 8 | `result_ar` | varchar2 | 30 | arabic |  | inspection result |
| 9 | `result_en` | varchar2 | 30 | english |  | inspection result |
| 10 | `inspection_reason_code` | number | 2 | english |  | inspection reason code |
| 11 | `reason_ar` | varchar2 | 30 | arabic |  | inspection reason |
| 12 | `reason_en` | varchar2 | 30 | english |  | inspection reason |
| 13 | `inspection_status` | char | 2 | english |  | inspection status code |
| 14 | `status_ar` | varchar2 | 150 | arabic |  | inspection status |
| 15 | `status_en` | varchar2 | 150 | english |  | inspection status |
| 16 | `report_date` | date |  | english |  | inspection report date |
| 17 | `offender_id` | number | 2 | english |  | offender id ( in case the offender is not license) |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
