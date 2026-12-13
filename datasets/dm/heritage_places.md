# Heritage Places

<p dir="rtl" lang="ar">المواقع التراثية</p>

Monthly visitor counts for heritage sites managed by Dubai Municipality, by heritage location, month and year.

| | |
|---|---|
| Publisher | Dubai Municipality |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | monthly (as published: at source “Monthly”; to the portal “Annually”) |
| Format stated | txt |
| Columns | 4 |
| Official page | [https://data.dubai/en/l/464582](https://data.dubai/en/l/464582) |
| API address | `https://apis.data.dubai/open/dm/dm_heritage_places-open-api` (needs a key from the portal) |
| Dataset key | `dm_heritage_places` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dm-location/dm_heritage_places-open` (now opens the portal's home page) |
| First published | 2020-08-06 |

**The publisher's description, first sentence:**

> This dataset provides monthly visitor counts for heritage sites managed by Dubai Municipality, broken down by heritage location, month visited, and year visited.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `heritage_location` | nvarchar | 80 | english | primary | name of heritage location |
| 2 | `year_visited` | nvarchar | 4 | english | primary | year visited |
| 3 | `month_visited` | nvarchar | 9 | english | primary | month visited |
| 4 | `number_of_visitors` | numeric | 22 | english | primary | number of monthly visitors |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
