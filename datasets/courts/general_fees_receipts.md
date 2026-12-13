# General Fees Receipts

<p dir="rtl" lang="ar">إيصالات الرسوم العامة</p>

Records of general fee receipts issued by Dubai Courts, with receipt type, year and serial number, receipt date, total and payment type.

| | |
|---|---|
| Publisher | Dubai Courts |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | real time (as published: at source “RealTime”; to the portal “Monthly”) |
| Format stated | xml |
| Columns | 9 |
| Official page | [https://data.dubai/en/l/464290](https://data.dubai/en/l/464290) |
| API address | `https://apis.data.dubai/open/courts/courts_general_fees_receipts-open-api` (needs a key from the portal) |
| Dataset key | `courts_general_fees_receipts` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/courts-records/courts_general_fees_receipts-open` (now opens the portal's home page) |
| First published | 2020-03-31 |

**The publisher's description, first sentence:**

> This dataset from Dubai Courts provides records of general fee receipts including receipt identifiers (type, year, and serial number), receipt date, total amount, and payment type, with optional references to related voucher (document) details.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `receipt_type_code` | numeric | 2 | english | primary | receipt code (primary key part1 of receipt) |
| 2 | `receipt_year` | numeric | 4 | english | primary | receipt year  (primary key part2 of receipt) |
| 3 | `receipt_serial_number` | numeric | 6 | english | primary | receipt serial number   (primary key part3 ofrecept) |
| 4 | `receipt_date` | date | 10 | english |  | the receipt date |
| 5 | `receipt_total` | numeric | 14,2 | english |  | the total amount of the receipt |
| 6 | `payment_type` | numeric | 1 | english |  | the payment type |
| 7 | `document_type_code` | numeric | 2 | english |  | voucher code (primary key part1 of voucher) |
| 8 | `document_year` | numeric | 4 | english |  | voucher year  (primary key part2 of voucher) |
| 9 | `document_serial_number` | numeric | 6 | english |  | voucher serial number   (primary key part3 of voucher) |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
