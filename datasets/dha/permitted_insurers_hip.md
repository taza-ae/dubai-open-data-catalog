# Permitted Insurers Providers

<p dir="rtl" lang="ar">المنشآت المرخصة لتزويد التأمين الصحي</p>

List of health insurance companies permitted to sell health insurance products in Dubai, with claim platform identifier, company name and permit status.

| | |
|---|---|
| Publisher | Dubai Health Authority |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | yearly (as published: at source “Others”; to the portal “Annually”) |
| Format stated | csv |
| Columns | 3 |
| Official page | [https://data.dubai/en/l/466867](https://data.dubai/en/l/466867) |
| API address | `https://apis.data.dubai/open/dha/dha_permitted_insurers_hip-open-api` (needs a key from the portal) |
| Dataset key | `dha_permitted_insurers_hip` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dha-permits/dha_permitted_insurers_hip-open` (now opens the portal's home page) |
| First published | 2021-12-28 |

**The publisher's description, first sentence:**

> This dataset provides the list of health insurance companies permitted by the Dubai Health Authority (DHA) to sell health insurance products in the Emirate of Dubai, including each company’s eClaimLink ID and current permit status.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `eclaimlink_id` | nvarchar | 20 | english | primary | eclaimlink id |
| 2 | `company_name` | nvarchar | 200 | english |  | company name |
| 3 | `status` | nvarchar | 50 | english |  | unconditional compliance: fully compliant with the requirements to be granted hip conditional compliance:  still needs to satisfy outstanding requirements by a deadline but in the meantime may continue to transact health insurance business in the emirate of dubai |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
