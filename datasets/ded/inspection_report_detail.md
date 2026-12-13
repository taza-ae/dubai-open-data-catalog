# Inspection Report Details

<p dir="rtl" lang="ar">تفاصيل تقارير التفتيش الصادرة عن دائرة الاقتصاد والسياحة</p>

Detail lines of inspection reports from the Department of Economy and Tourism, with report serial, inspection type, offence type in Arabic and English, and offence value.

| | |
|---|---|
| Publisher | Dubai Department of Economy and Tourism |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | weekly (as published: to the portal “Weekly”) |
| Format stated | N/A |
| Columns | 6 |
| Official page | [https://data.dubai/en/l/465322](https://data.dubai/en/l/465322) |
| API address | `https://apis.data.dubai/open/ded/ded_inspection_report_detail-open-api` (needs a key from the portal) |
| Dataset key | `ded_inspection_report_detail` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/ded-inspections/ded_inspection_report_detail-open` (now opens the portal's home page) |
| First published | 2018-02-15 |

**The publisher's description, first sentence:**

> This dataset provides detailed records of inspection reports issued by the Dubai Department of Economy and Tourism (DET), including the inspection report serial, inspection type code, offence type (Arabic and English), and the associated offence value.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `inspection_report_serial` | number | 10 | english | primary | inspection report number |
| 2 | `inspection_type_code` | number | 2 | english | primary | inspection type code |
| 3 | `offence_type_code` | number | 4 | english | primary | offence type code |
| 4 | `offence_type_ar` | varchar2 | 500 | arabic |  | offence type |
| 5 | `offence_type_en` | varchar2 | 500 | english |  | offence type |
| 6 | `offence_value` | number | 10 | english |  | offence amount |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
