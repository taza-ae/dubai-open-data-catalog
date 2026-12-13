# Initial Approval Activities

<p dir="rtl" lang="ar">الأنشطة الاقتصادية المرتبطة بطلبات الموافقة المبدئية</p>

List of business activities attached to each initial approval application, with activity code, description in Arabic and English, date added and initial approval number.

| | |
|---|---|
| Publisher | Dubai Department of Economy and Tourism |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | weekly (as published: at source “Weekly”; to the portal “Annually”) |
| Format stated | txt |
| Columns | 5 |
| Official page | [https://data.dubai/en/l/465226](https://data.dubai/en/l/465226) |
| API address | `https://apis.data.dubai/open/ded/ded_initial_approval_activities-open-api` (needs a key from the portal) |
| Dataset key | `ded_initial_approval_activities` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/ded-approvals/ded_initial_approval_activities-open` (now opens the portal's home page) |
| First published | 2018-02-15 |

**The publisher's description, first sentence:**

> This dataset lists the business activities attached to each Initial Approval application, published by the Dubai Department of Economy and Tourism (DET).

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `activity_code` | char | 6 | english | primary | activity code |
| 2 | `activity_desc_ar` | varchar2 | 500 | arabic |  | activity description |
| 3 | `activity_desc_en` | varchar2 | 500 | english |  | activity description |
| 4 | `add_date` | date |  | english |  | activity add date |
| 5 | `initial_approval_number` | number | 10 | english | primary, foreign | initial approval number (key to join initial approval dataset with initial approval activities dataset) |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
