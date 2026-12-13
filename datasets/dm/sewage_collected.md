# Sewage Collected

<p dir="rtl" lang="ar">مياه الصرف الصحي المجمعة</p>

Monthly volume of sewage collected in Dubai, in cubic metres, reported by year and month.

| | |
|---|---|
| Publisher | Dubai Municipality |
| Kind | dataset |
| Theme on the portal | Quality of Life |
| Updated | monthly (as published: at source “Monthly”; to the portal “Annually”) |
| Format stated | XLSX |
| Columns | 4 |
| Official page | [https://data.dubai/en/l/469152](https://data.dubai/en/l/469152) |
| API address | `https://apis.data.dubai/open/dm/dm_sewage_collected-open-api` (needs a key from the portal) |
| Dataset key | `dm_sewage_collected` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dm-records/dm_sewage_collected-open` (now opens the portal's home page) |
| First published | 2018-10-10 |

**The publisher's description, first sentence:**

> This dataset provides monthly volumes of sewage collected in Dubai, reported by year and month with measurements in cubic meters (m³).

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `year` | number | 10 | english | primary | sewage collected year |
| 2 | `month` | nstring | 10 | english | primary | sewage collected month |
| 3 | `volume` | number | 8 | english |  | sewage collected volume |
| 4 | `unit` | nstring | 2 | english |  | sewage measured unit |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
