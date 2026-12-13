# Business Activities

<p dir="rtl" lang="ar">أنشطة الأعمال</p>

Official register of business activities, with activity codes, ISIC Rev.4 mapping, bilingual names and descriptions, and the group and category of each activity.

| | |
|---|---|
| Publisher | Dubai Department of Economy and Tourism |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | weekly (as published: at source “Others”; to the portal “Weekly”) |
| Format stated | csv |
| Columns | 10 |
| Official page | [https://data.dubai/en/l/460355](https://data.dubai/en/l/460355) |
| API address | `https://apis.data.dubai/open/ded/ded_business_activities-open-api` (needs a key from the portal) |
| Dataset key | `ded_business_activities` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/ded-licenses/ded_business_activities-open` (now opens the portal's home page) |
| First published | 2020-11-11 |

**The publisher's description, first sentence:**

> This dataset provides the official register of business activities in Dubai, including activity codes, ISIC Rev.4 mappings, bilingual names and descriptions, and the corresponding activity groups and categories.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `activity_code` | nvarchar | 30 | english | primary | activity code |
| 2 | `activity_code_isic4` | nvarchar | 30 | english |  | activity code isic4 |
| 3 | `activity_name_ar` | nvarchar | 500 | arabic |  | activity name (a) |
| 4 | `activity_name_en` | nvarchar | 500 | english |  | activity name (e) |
| 5 | `activity_desc_ar` | nvarchar | 1500 | arabic |  | activity description (a) |
| 6 | `activity_desc_en` | nvarchar | 1500 | english |  | activity description â‚¬ |
| 7 | `activity_category_ar` | nvarchar | 500 | arabic |  | activity category (a) |
| 8 | `activity_category_en` | nvarchar | 500 | english | primary | activity category (e) |
| 9 | `activity_group_ar` | nvarchar | 500 | arabic | primary | activity group (a) |
| 10 | `activity_group_en` | nvarchar | 500 | english |  | activity group (e) |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
