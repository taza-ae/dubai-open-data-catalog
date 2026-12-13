# License Business Activities

<p dir="rtl" lang="ar">الأنشطة الاقتصادية المسجلة على رخص الأعمال</p>

List of business activities attached to each licence, with activity code and description, active or cancelled status, and dates added or cancelled.

| | |
|---|---|
| Publisher | Dubai Department of Economy and Tourism |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | weekly (as published: at source “Weekly”; to the portal “Annually”) |
| Format stated | txt |
| Columns | 9 |
| Official page | [https://data.dubai/en/l/465480](https://data.dubai/en/l/465480) |
| API address | `https://apis.data.dubai/open/ded/ded_license_activities-open-api` (needs a key from the portal) |
| Dataset key | `ded_license_activities` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/ded-licenses/ded_license_activities-open` (now opens the portal's home page) |
| First published | 2018-02-15 |

**The publisher's description, first sentence:**

> This dataset provides the list of business activities associated with each license, including activity codes and descriptions, status (active/canceled), and the dates activities were added or canceled.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `activity_code` | char | 30 | english | primary | activity code |
| 2 | `activity_desc_ar` | varchar2 | 500 | arabic |  | activity description |
| 3 | `activity_desc_en` | varchar2 | 500 | english |  | activity description |
| 4 | `activity_status_code` | char | 2 | english |  | activity status code |
| 5 | `activity_status_desc_ar` | varchar2 | 150 | arabic |  | activity status (e.g. active, canceled etc..) |
| 6 | `activity_status_desc_en` | varchar2 | 150 | english |  | activity status (e.g. active, canceled etc..) |
| 7 | `add_date` | date |  | english | primary | date when activity was added to the license |
| 8 | `cancel_date` | date |  | english |  | date when activity was canceled from the license |
| 9 | `license_number` | number | 10 | english | primary, foreign | license number (key to join license master with license activities) |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
