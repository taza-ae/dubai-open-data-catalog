# Preferential Tarrif Agreement Countries

<p dir="rtl" lang="ar">الدول المشمولة باتفاقيات تفضيلية للتعرفة أو للتجارة</p>

List of countries with which the United Arab Emirates has preferential tariff agreements, with country name and UN code, agreement type, issuing agency and validity dates.

| | |
|---|---|
| Publisher | Dubai Customs |
| Kind | dataset |
| Theme on the portal | Trade |
| Updated | daily (as published: at source “Daily”; to the portal “Annually”) |
| Format stated | csv |
| Columns | 6 |
| Official page | [https://data.dubai/en/l/467408](https://data.dubai/en/l/467408) |
| API address | `https://apis.data.dubai/open/customs/customs_preferential_agreement_countries-open-api` (needs a key from the portal) |
| Dataset key | `customs_preferential_agreement_countries` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dc-local-taxes/customs_agreement_countries-open` (now opens the portal's home page) |
| First published | 2019-04-30 |

**The publisher's description, first sentence:**

> This dataset provides a list of countries with which the United Arab Emirates has preferential tariff or trade agreements, including country name/UN code, agreement reference, type, and issue and end dates.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `countryuncode` | nstring | 255 | english |  | country code |
| 2 | `countryname` | nstring | 255 | english |  | name of the country |
| 3 | `agreementtype` | decimal | 22,2 | english |  | type of the agreement |
| 4 | `issuingagency` | nstring | 256 | english |  | reference/notification number of the agreement |
| 5 | `issuingdate` | datetime |  | english |  | date of issue of the agreement |
| 6 | `enddate` | datetime |  | english |  | end date of the agreement |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
