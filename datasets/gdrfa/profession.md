# List of Professions

<p dir="rtl" lang="ar">قائمة المهن</p>

Reference list of professions kept by the identity and foreigners affairs directorate, with a profession identifier and names in English and Arabic.

| | |
|---|---|
| Publisher | General Directorate of Identity and Foreigners Affairs Dubai |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | when changed (as published: at source “Others”; to the portal “OnDemand”) |
| Format stated | csv |
| Columns | 3 |
| Official page | [https://data.dubai/en/l/467544](https://data.dubai/en/l/467544) |
| API address | `https://apis.data.dubai/open/gdrfa/gdrfa_profession-open-api` (needs a key from the portal) |
| Dataset key | `gdrfa_profession` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/gdrfa-general/gdrfa_profession-open` (now opens the portal's home page) |
| First published | 2018-02-16 |

**The publisher's description, first sentence:**

> This dataset provides a reference list of professions maintained by the General Directorate of Identity and Foreigners Affairs Dubai (GDRFA Dubai), including a GDRFA-specific Profession ID and the profession name in both English and Arabic.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `professionid` | number | 9 |  | primary | id of the profession (gdrfa specific) |
| 2 | `professiondescen` | nvarchar | 150 | english |  | latin description |
| 3 | `professiondescar` | nvarchar | 150 | arabic |  | arabic description |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
