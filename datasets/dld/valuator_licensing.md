# Licensed Real Estate Valuators

<p dir="rtl" lang="ar">قائمة بالمقيّمين العقاريين المرخصين</p>

Register of licensed real estate valuators and their valuation companies, with identifiers, names in Arabic and English, nationality, gender and company licence start and end dates.

| | |
|---|---|
| Publisher | Dubai Land Department |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | daily (as published: at source “Daily”; to the portal “Annually”) |
| Format stated | csv |
| Columns | 14 |
| Official page | [https://data.dubai/en/l/470367](https://data.dubai/en/l/470367) |
| API address | `https://apis.data.dubai/open/dld/dld_valuator_licensing-open-api` (needs a key from the portal) |
| Dataset key | `dld_valuator_licensing` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dld-valuations/dld_valuator_licensing-open` (now opens the portal's home page) |
| First published | 2023-10-04 |

**The publisher's description, first sentence:**

> This dataset provides a register of licensed real estate valuators and their associated valuation companies in Dubai, including valuator and company identifiers, names (Arabic/English), nationality, gender, and the company trade license start and end dates.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `valuation_company_number` | numeric | 10 | english | primary | valuation company unique number |
| 2 | `valuation_company_name_ar` | nvarchar | 200 | arabic |  | valuation company name in arabic |
| 3 | `valuation_company_name_en` | nvarchar | 200 | english |  | valuation company name in english |
| 4 | `valuator_number` | numeric | 10 | english | primary | valuator unique number |
| 5 | `valuator_name_ar` | nvarchar | 200 | arabic |  | valuator name in arabic |
| 6 | `valuator_name_en` | nvarchar | 200 | english |  | valuator name in english |
| 7 | `valuator_nationality_id` | numeric | 10 | english |  | valuator nationality uniqe id |
| 8 | `valuator_nationality_ar` | nvarchar | 100 | arabic |  | valuator nationality in arabic |
| 9 | `valuator_nationality_en` | nvarchar | 100 | english |  | valuator nationality in english |
| 10 | `gender_id` | numeric | 1 | english |  | gender code of the valuator |
| 11 | `gender_ar` | nvarchar | 10 | arabic |  | valuator gender in arabic |
| 12 | `gender_en` | nvarchar | 10 | english |  | valuator gender in english |
| 13 | `license_start_date` | nvarchar | 10 | english |  | valuation company trade license issuence date |
| 14 | `license_end_date` | nvarchar | 10 | english |  | valuation company trade license expiry date |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
