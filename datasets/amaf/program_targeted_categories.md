# Program Targeted Categories

<p dir="rtl" lang="ar">فئات البرامج المستهدفة من مصارف الوقف</p>

Targeted spending categories for each endowment programme, with programme number, name and status, the charity category and the percentage allocated to it.

| | |
|---|---|
| Publisher | Endowment and Minors' Trust Foundation |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | real time (as published: at source “RealTime”; to the portal “Annually”) |
| Format stated | csv |
| Columns | 5 |
| Official page | [https://data.dubai/en/l/467552](https://data.dubai/en/l/467552) |
| API address | `https://apis.data.dubai/open/amaf/amaf_program_targeted_categories-open-api` (needs a key from the portal) |
| Dataset key | `amaf_program_targeted_categories` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/awqaf-minors-affairs-foundation/amaf_program_targeted_categories-open` (now opens the portal's home page) |
| First published | 2019-12-25 |

**The publisher's description, first sentence:**

> This dataset lists the targeted charity spending categories for each endowment program or campaign, including the program number, name and status, the targeted charity category, and the allocated percentage for each category.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `program_number` | nvarchar | 20 | mix | primary | program number |
| 2 | `program_name` | nvarchar | 100 | mix |  | program name |
| 3 | `program_status` | nvarchar | 20 | mix |  | program status |
| 4 | `targeted_charity_category` | nvarchar | 100 | mix | primary | targeted charity category name |
| 5 | `percentage` | numeric | 3 | mix |  | how much should we spend on this category from the program collections |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
