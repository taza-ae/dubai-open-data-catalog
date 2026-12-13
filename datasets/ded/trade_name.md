# Registered Trade Names in Dubai

<p dir="rtl" lang="ar">سجل الأسماء التجارية في دبي</p>

Register of trade names in Dubai, with serial number, Arabic and English names, linked trade licence number and issue, expiry and cancellation dates.

| | |
|---|---|
| Publisher | Dubai Department of Economy and Tourism |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | weekly (as published: to the portal “Weekly”) |
| Format stated | N/A |
| Columns | 7 |
| Official page | [https://data.dubai/en/l/469963](https://data.dubai/en/l/469963) |
| API address | `https://apis.data.dubai/open/ded/ded_trade_name-open-api` (needs a key from the portal) |
| Dataset key | `ded_trade_name` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/ded-registration/ded_trade_name-open` (now opens the portal's home page) |
| First published | 2018-02-15 |

**The publisher's description, first sentence:**

> This dataset provides a register of trade names in Dubai, including the trade name serial number, Arabic and English trade names, associated trade license number, and key dates (issue, expiry, and cancellation).

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `trade_name_serial` | number | 9 | english | primary | trade name serial number |
| 2 | `trade_name_ar` | varchar2 | 200 | arabic |  | trade name |
| 3 | `trade_name_en` | varchar2 | 200 | english |  | trade name |
| 4 | `license_number` | number | 10 | english |  | trade license number issued by ded |
| 5 | `issue_date` | date |  | english |  | trade name issue date |
| 6 | `expiry_date` | date |  | english |  | trade name expiry date |
| 7 | `cancel_date` | date |  | english |  | trade name cancelation date |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
