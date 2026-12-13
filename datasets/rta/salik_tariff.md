# Salik Tariff

<p dir="rtl" lang="ar">التعرفة المرورية لنظام سالك</p>

Salik road toll tariff amounts, with one fare figure reported for each year and month.

| | |
|---|---|
| Publisher | Roads and Transport Authority |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | when changed (as published: at source “upon policy changes”; to the portal “Monthly”) |
| Format stated | Text File |
| Columns | 3 |
| Official page | [https://data.dubai/en/l/468864](https://data.dubai/en/l/468864) |
| API address | `https://apis.data.dubai/open/rta/rta_salik_tariff-open-api` (needs a key from the portal) |
| Dataset key | `rta_salik_tariff` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/rta-archive/rta_salik_tariff-open` (now opens the portal's home page) |
| First published | 2018-03-07 |

**The publisher's description, first sentence:**

> This dataset provides the Salik toll tariff amounts by reporting year and month.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `year` | int |  | english / arabic |  | year of reporting |
| 2 | `month` | varchar | 3 | english / arabic |  | month of reporting |
| 3 | `fare` | float |  | english / arabic |  | salik tariff amount |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
