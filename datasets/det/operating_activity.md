# Operating activities

<p dir="rtl" lang="ar">الأنشطة العاملة</p>

Register of activities a licence operates, with activity codes, issuing authority, dates added and cancelled, and status.

| | |
|---|---|
| Publisher | Dubai Department of Economy and Tourism |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | daily (as published: at source “Daily”; to the portal “Daily”) |
| Format stated | csv |
| Columns | 9 |
| Official page | [https://data.dubai/en/l/559062947](https://data.dubai/en/l/559062947) |
| API address | `https://apis.data.dubai/open/det/det_operating_activity-open-api` (needs a key from the portal) |
| Dataset key | `det_operating_activity` |

**The publisher's description, first sentence:**

> The operating activities linked to the license must be used by service providers to determine which activities are permitted under the license.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `id` | int | 10 | english | primary | autoincrement integer |
| 2 | `licence` | int | 10 | english |  | fk to licence table |
| 3 | `activitycode` | nvarchar | 512 | english |  | fk to activity |
| 4 | `issueauthority` | int | 512 | english |  | datetime |
| 5 | `adddate` | nvarchar | 30 | english |  | datetime |
| 6 | `canceldate` | nvarchar | 30 | english |  | datetime |
| 7 | `status` | int | 10 | english |  | fk to status |
| 8 | `activityspecification` | nvarchar | 512 | english |  | fk to activity specification |
| 9 | `isprimary` | nvarchar | 1 | english |  | primay activity indicator |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
