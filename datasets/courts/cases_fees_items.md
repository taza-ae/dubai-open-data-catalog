# Cases Fees Items

<p dir="rtl" lang="ar">بنود رسوم القضايا</p>

Reference list of court case fee items, with item code, Arabic description, whether it is a fee or a security deposit, and the amount.

| | |
|---|---|
| Publisher | Dubai Courts |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | monthly (as published: at source “Monthly”; to the portal “Monthly”) |
| Format stated | csv |
| Columns | 4 |
| Official page | [https://data.dubai/en/l/460441](https://data.dubai/en/l/460441) |
| API address | `https://apis.data.dubai/open/courts/courts_cases_fees_items-open-api` (needs a key from the portal) |
| Dataset key | `courts_cases_fees_items` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/courts-records/courts_cases_fees_items-open` (now opens the portal's home page) |
| First published | 2020-12-29 |

**The publisher's description, first sentence:**

> This dataset, published by Dubai Courts, provides a reference list of case fee items including the fee item code, Arabic description, charge type (fee or security deposit), and the applicable amount (or an indication that it is calculated).

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `fees_item_code` | numeric | 6 | english | primary | unqiue key of the item fees |
| 2 | `fees_item_description` | nvarchar | 150 | arabic |  | description of the fees in arabic |
| 3 | `charges_flag` | nvarchar | 20 | arabic |  | states if the amount paid is a fee or a security deposit |
| 4 | `fees_item_value` | decimal | 10,2 | english |  | the amount to be paid, if null then it is calculated |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
