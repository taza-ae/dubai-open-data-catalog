# Payment Vouchers Details

<p dir="rtl" lang="ar">تفاصيل سندات الصرف</p>

Line items of payment vouchers, with charge type, ledger identifier and description and amount for each line, linked to the voucher header by number.

| | |
|---|---|
| Publisher | Dubai Municipality |
| Kind | dataset |
| Theme on the portal | Digital Society |
| Updated | real time (as published: at source “RealTime”; to the portal “Monthly”) |
| Format stated | txt |
| Columns | 7 |
| Official page | [https://data.dubai/en/l/466797](https://data.dubai/en/l/466797) |
| API address | `https://apis.data.dubai/open/dm/dm_payment_vouchers_details-open-api` (needs a key from the portal) |
| Dataset key | `dm_payment_vouchers_details` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dm-transactions/dm_payment_vouchers_details-open` (now opens the portal's home page) |
| First published | 2020-10-01 |

**The publisher's description, first sentence:**

> This dataset, published by Dubai Municipality, provides detailed line items for each payment voucher, including charge type, associated ledger information, and the amount recorded per line.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `voucher_details_id` | numeric | 22 | english | primary | primary key of the data set |
| 2 | `voucher_no` | nvarchar | 100 | english |  | payment voucher number |
| 3 | `voucher_header_id` | numeric | 22 | english |  | fk to connect payment voucher dataset |
| 4 | `charge_type` | nvarchar | 100 | english |  | charge type description |
| 5 | `ledger_id` | nvarchar | 50 | english |  | financial ledger id |
| 6 | `ledger_description` | nvarchar | 500 | english |  | financial ledger description |
| 7 | `line_amount` | numeric | 22 | english |  | voucher line amout |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
