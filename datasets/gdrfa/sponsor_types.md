# Visa Sponsor Types

<p dir="rtl" lang="ar">أنواع الكفلاء للتأشيرات/الفيز</p>

List of visa sponsor types used by the identity and foreigners affairs directorate, with a unique identifier and Arabic and English descriptions.

| | |
|---|---|
| Publisher | General Directorate of Identity and Foreigners Affairs Dubai |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | when changed (as published: at source “Others”; to the portal “OnDemand”) |
| Format stated | csv |
| Columns | 3 |
| Official page | [https://data.dubai/en/l/469759](https://data.dubai/en/l/469759) |
| API address | `https://apis.data.dubai/open/gdrfa/gdrfa_sponsor_types-open-api` (needs a key from the portal) |
| Dataset key | `gdrfa_sponsor_types` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/gdrfa-general/gdrfa_sponsor_types-open` (now opens the portal's home page) |
| First published | 2018-02-16 |

**The publisher's description, first sentence:**

> This dataset lists the sponsor types used by the General Directorate of Identity and Foreigners Affairs Dubai (GDRFA Dubai), providing each type’s unique identifier and its Arabic and English descriptions.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `sponsortypeid` | number | 9 |  | primary | id of the sponsor type (gdrfa specific) |
| 2 | `sponsortypedescen` | nvarchar | 150 | english |  | latin description |
| 3 | `sponsortypedescar` | nvarchar | 150 | arabic |  | arabic description |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
