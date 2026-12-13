# Commerce Registry Activities

<p dir="rtl" lang="ar">أنشطة السجل التجاري في دبي</p>

List of licensed business activities held by commerce registry entries, with activity code and description, status, and the dates each was added or cancelled.

| | |
|---|---|
| Publisher | Dubai Department of Economy and Tourism |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | weekly (as published: to the portal “Weekly”) |
| Format stated | N/A |
| Columns | 10 |
| Official page | [https://data.dubai/en/l/460561](https://data.dubai/en/l/460561) |
| API address | `https://apis.data.dubai/open/ded/ded_commerce_registry_activities-open-api` (needs a key from the portal) |
| Dataset key | `ded_commerce_registry_activities` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/ded-registration/ded_commerce_registry_activities-open` (now opens the portal's home page) |
| First published | 2018-02-15 |

**The publisher's description, first sentence:**

> This dataset provides a commerce-registry-level list of licensed business activities in Dubai, including activity codes and descriptions, status (code and label), and key dates such as addition and cancellation.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `license_number` | number | 10 | english | primary, foreign | license number (key to join license master with license activities) |
| 2 | `register_serial_number` | number | 10 | english | primary | commercial register number |
| 3 | `commerce_registry_actv_code` | char | 6 | english | primary | activity code |
| 4 | `activity_desc_ar` | varchar2 | 500 | arabic |  | activity description |
| 5 | `activity_desc_en` | varchar2 | 500 | english |  | activity description |
| 6 | `activity_status_code` | char | 2 | english | primary | activity status code |
| 7 | `activity_status_desc_ar` | varchar2 | 150 | arabic |  | activity status description |
| 8 | `activity_status_desc_en` | varchar2 | 150 | english |  | activity status description |
| 9 | `add_date` | date |  | english | primary | activity add date |
| 10 | `cancel_date` | date |  | english |  | activity cancelation date |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
