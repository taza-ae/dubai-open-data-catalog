# Preferential Agreement Commodities

<p dir="rtl" lang="ar">السلع المشمولة باتفاقيات تفضيلية</p>

List of commodities eligible for preferential customs duty rates under tariff agreements, with commodity code and name, duty percentage, agreement type, issuing agency and validity dates.

| | |
|---|---|
| Publisher | Dubai Customs |
| Kind | dataset |
| Theme on the portal | Trade |
| Updated | daily (as published: at source “Daily”; to the portal “Annually”) |
| Format stated | csv |
| Columns | 7 |
| Official page | [https://data.dubai/en/l/467392](https://data.dubai/en/l/467392) |
| API address | `https://apis.data.dubai/open/customs/customs_preferential_agreement_commodities-open-api` (needs a key from the portal) |
| Dataset key | `customs_preferential_agreement_commodities` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dc-records/customs_preferential_agreement_commodities-open` (now opens the portal's home page) |
| First published | 2019-04-30 |

**The publisher's description, first sentence:**

> This dataset lists commodities that are eligible for preferential customs duty rates under UAE tariff agreements with partner countries or blocs.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `commoditycode` | nstring | 8 | english |  | commodity code |
| 2 | `commodityname` | nstring | 100 | english |  | name of the commodity |
| 3 | `dutypercentage` | numeric | 22 | english |  | duty rate as per the agreement |
| 4 | `agreementtype` | numeric | 22 | english |  | type of the agreement |
| 5 | `issuingagency` | nstring | 256 | english |  | reference/notification number of the agreement |
| 6 | `issuingdate` | datetime | 256 | english |  | date of issue of the agreement |
| 7 | `enddate` | datetime | 256 | english |  | end date of the agreement |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
