# Preferential Agreement Register

<p dir="rtl" lang="ar">سجل الاتفاقيات التفضيلية</p>

Customs register of commodities eligible for preferential duty rates, linking commodity and agreement codes to countries, agreement type, issuing agency, validity dates and duty percentage.

| | |
|---|---|
| Publisher | Dubai Customs |
| Kind | dataset |
| Theme on the portal | Trade |
| Updated | monthly (as published: at source “Others”; to the portal “Monthly”) |
| Format stated | csv |
| Columns | 11 |
| Official page | [https://data.dubai/en/l/467422](https://data.dubai/en/l/467422) |
| API address | `https://apis.data.dubai/open/customs/customs_preferential_agreement_register-open-api` (needs a key from the portal) |
| Dataset key | `customs_preferential_agreement_register` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dc-registers/customs_preferential_agreement_register-open` (now opens the portal's home page) |
| First published | 2025-01-30 |

**The publisher's description, first sentence:**

> This dataset provides Dubai Customs’ register of commodities eligible for preferential duty rates under UAE tariff agreements with partner countries and blocs.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `preferentialagreementregisterid` | numeric | 19 | english | primary | unique identifier for preferential rate for a commodity |
| 2 | `agreementcode` | numeric | 22 | english |  | agreement code |
| 3 | `commoditycode` | nvarchar | 16 | english |  | commodity code |
| 4 | `commoditydescription` | nvarchar | 1000 | mix |  | description of the commodity |
| 5 | `countryuncode` | nvarchar | 255 | english |  | country code (iso 3166-1 alpha-2 code) |
| 6 | `countryname` | nvarchar | 255 | mix |  | name of the country |
| 7 | `agreementtype` | numeric | 10 | english |  | type of the agreement |
| 8 | `issuingagency` | nvarchar | 256 | mix |  | issuing authority name |
| 9 | `registerfromdate` | timestamp | 25 | english |  | start date of preferential tariff |
| 10 | `registertodate` | timestamp | 25 | english |  | end date of preferential tariff |
| 11 | `dutypercentage` | decimal | 19,2 | english |  | preferential duty rate as per the agreement |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
