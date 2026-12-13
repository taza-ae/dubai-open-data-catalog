# Notary Fees Receipts

<p dir="rtl" lang="ar">إيصالات رسوم كاتب العدل</p>

Records of notary fee receipts, with receipt type, year and serial number, receipt date, total, payment type and the notarised document each receipt relates to.

| | |
|---|---|
| Publisher | Dubai Courts |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | real time (as published: at source “RealTime”; to the portal “Monthly”) |
| Format stated | N/A |
| Columns | 9 |
| Official page | [https://data.dubai/en/l/466601](https://data.dubai/en/l/466601) |
| API address | `https://apis.data.dubai/open/courts/courts_notary_fees_receipts-open-api` (needs a key from the portal) |
| Dataset key | `courts_notary_fees_receipts` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/courts-records/courts_notary_fees_receipts-open` (now opens the portal's home page) |
| First published | 2020-03-01 |

**The publisher's description, first sentence:**

> This dataset provides records of notary public fee receipts issued by Dubai Courts, including receipt identifiers (type, year, and serial number), receipt date, total amount, payment type, and references to the related notarized document including type, year, and serial number.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `receipt_type_code` | numeric | 2 | english | primary | receipt_type_code |
| 2 | `receipt_year` | numeric | 4 | english | primary | receipt_year |
| 3 | `receipt_serial_number` | numeric | 6 | english | primary | receipt_serial_number |
| 4 | `receipt_date` | datetime |  | english |  | receipt_date |
| 5 | `receipt_total` | decimal | 14,2 | english |  | receipt_total |
| 6 | `payment_type` | numeric | 1 | english |  | payment_type |
| 7 | `document_type_code` | numeric | 2 | english |  | document_type_code |
| 8 | `document_year` | numeric | 4 | english |  | document_year |
| 9 | `document_serial_number` | numeric | 6 | english |  | document_serial_number |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
