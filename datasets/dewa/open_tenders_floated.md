# Floated Open Tenders

<p dir="rtl" lang="ar">المناقصات المفتوحة</p>

List of open tenders floated by the electricity and water authority, with tender number, description, floating and closing dates, tender fee and status.

| | |
|---|---|
| Publisher | Dubai Electricity and Water Authority |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | when changed (as published: at source “Upon transaction”; to the portal “Monthly”) |
| Format stated | Text File |
| Columns | 7 |
| Official page | [https://data.dubai/en/l/466719](https://data.dubai/en/l/466719) |
| API address | `https://apis.data.dubai/open/dewa/dewa_open_tenders_floated-open-api` (needs a key from the portal) |
| Dataset key | `dewa_open_tenders_floated` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dewa-procurement/dewa_open_tenders_floated-open` (now opens the portal's home page) |
| First published | 2018-02-16 |

**The publisher's description, first sentence:**

> This dataset lists open tenders floated by Dubai Electricity and Water Authority (DEWA), including tender reference number, description, floating and closing dates, tender fee, and current status.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `sr` | number and text | 100 | mix |  | linenumber |
| 2 | `tender_no` | number and text | 250 | mix | primary | tender /rfx reference number |
| 3 | `description` | number and text | 500 | mix |  | description of the tender |
| 4 | `floating_date` | number and text | 30 | mix |  | opening date of the tender |
| 5 | `closing_date` | number and text | 30 | mix |  | closing date of the tender |
| 6 | `tender_fee` | number and text | 5 | mix |  | non refundable tender fee to be paid to get the tender document |
| 7 | `tender_status` | text | 50 | mix |  | status of the tender like open, closed, extended, etc. |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
