# List of Countries

<p dir="rtl" lang="ar">قائمة الدول بالمعرفات والرموز</p>

Reference list of countries, with an immigration directorate country ID, English and Arabic names and ISO alpha-2 and alpha-3 codes.

| | |
|---|---|
| Publisher | General Directorate of Identity and Foreigners Affairs Dubai |
| Kind | dataset |
| Theme on the portal | Population |
| Updated | weekly (as published: at source “Others”; to the portal “Weekly”) |
| Format stated | csv |
| Columns | 5 |
| Official page | [https://data.dubai/en/l/461834](https://data.dubai/en/l/461834) |
| API address | `https://apis.data.dubai/open/gdrfa/gdrfa_country-open-api` (needs a key from the portal) |
| Dataset key | `gdrfa_country` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/gdrfa-general/gdrfa_country-open` (now opens the portal's home page) |
| First published | 2021-08-23 |

**The publisher's description, first sentence:**

> A reference list of countries including a General Directorate of Identity and Foreigners Affairs Dubai-specific country ID, English and Arabic country names, and ISO 3166-1 alpha-2 and alpha-3 codes.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `countryid` | numeric | 9 | other | primary | id of the conutry (gdrfa specific) |
| 2 | `countrynameen` | nvarchar | 150 | english |  | latin name of country |
| 3 | `countrynamear` | nvarchar | 150 | arabic |  | arabic name of country |
| 4 | `countryiso3code` | nvarchar | 3 | english |  | iso 3166-1 alpha-3  code of the country |
| 5 | `countryiso2code` | nvarchar | 2 | english |  | iso 3166-1 alpha-2 code of the country |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
