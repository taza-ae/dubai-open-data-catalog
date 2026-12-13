# Dubai Government Services Prices

<p dir="rtl" lang="ar">أسعار الخدمات الحكومية في دبي</p>

Prices of Dubai Government services, covering fees, fines, tariffs and taxes, with Arabic and English service names, amounts and the government entity involved.

| | |
|---|---|
| Publisher | Department of Finance |
| Kind | dataset |
| Theme on the portal | Prices |
| Updated | quarterly (as published: at source “Other”; to the portal “Quarterly”) |
| Format stated | Text File |
| Columns | 23 |
| Official page | [https://data.dubai/en/l/464366](https://data.dubai/en/l/464366) |
| API address | `https://apis.data.dubai/open/dof/dof_government_service_prices-open-api` (needs a key from the portal) |
| Dataset key | `dof_government_service_prices` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dof-pricing/dof_government_service_prices-open` (now opens the portal's home page) |
| First published | 2018-02-15 |

**The publisher's description, first sentence:**

> This dataset provides detailed information on Dubai Government service prices, including fees, fines, tariffs/charges and related taxes, with service and fee names in Arabic and English, amount, collection cycle, status, sector, revenue type, and the governing legislation.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `servicefeescode` | character | 255 | mix | primary | primary key value |
| 2 | `entitytype_en` | character | 255 | mix |  | the type of the entity whether it is under dubai's government or not, english |
| 3 | `entitytype_ar` | character | 255 | mix |  | the type of the entity whether it is under dubai's government or not, arabic |
| 4 | `sector_en` | character | 255 | mix |  | the name of the sector that the fee type falls under, english |
| 5 | `sector_ar` | character | 255 | mix |  | the name of the sector that the fee type falls under, arabic |
| 6 | `governmententity_en` | character | 255 | mix |  | the name of the government entity that the fee is provided through, english |
| 7 | `governmententity_ar` | character | 255 | mix |  | the name of the government entity that the fee is provided through, arabic |
| 8 | `revenuetype_en` | character | 255 | mix |  | the type of the revenue that comes from a certain service. (e.g. permits, license, certificates, administrative revenues etc.), english |
| 9 | `revenuetype_ar` | character | 255 | mix |  | the type of the revenue that comes from a certain service. (e.g. permits, license, certificates, administrative revenues etc.), arabic |
| 10 | `servicename_en` | character | 2048 | mix |  | the name of the main service which is provided by government to people living within its jurisdiction, either directly (through the public sector) or by financing provision of services, english |
| 11 | `servicename_ar` | character | 2048 | mix |  | the name of the main service which is provided by government to people living within its jurisdiction, either directly (through the public sector) or by financing provision of services, arabic |
| 12 | `feename_en` | character | 2048 | mix |  | the name of the fee line, sometimes can reflect the same service name and sometimes can include different fees for one service (for example issue, renew & replacement of trade license). it also includes the name of the fee/fines. english |
| 13 | `feename_ar` | character | 2048 | mix |  | the name of the fee line, sometimes can reflect the same service name and sometimes can include different fees for one service (for example issue, renew & replacement of trade license). it also includes the name of the fee/fines. arabic |
| 14 | `pricingtype_en` | character | 255 | mix |  | services which are provided by the government may be priced as: fee, tariff, or charge as per the government pricing law. while penalties considered as fine. this classification helps to ease the different comparisons made based on it, english |
| 15 | `pricingtype_ar` | character | 255 | mix |  | services which are provided by the government may be priced as: fee, tariff, or charge as per the government pricing law. while penalties considered as fine. this classification helps to ease the different comparisons made based on it, arabic |
| 16 | `collectioncycle_en` | character | 255 | mix |  | shows when is the amount due for payment, whether its annually, monthly, or as per request etc. english |
| 17 | `collectioncycle_ar` | character | 255 | mix |  | shows when is the amount due for payment, whether its annually, monthly, or as per request etc. arabic |
| 18 | `feestatus_en` | character | 255 | mix |  | the status of the fees and fines, whether it is active, non-active, or amended (manual entry of data). english |
| 19 | `feestatus_ar` | character | 255 | mix |  | the status of the fees and fines, whether it is active, non-active, or amended (manual entry of data). arabic |
| 20 | `amount_en` | character | 255 | mix |  | the sum of money paid by the customer against the fee line, or as a penalty against the fine. english |
| 21 | `amount_ar` | character | 255 | mix |  | the sum of money paid by the customer against the fee line, or as a penalty against the fine. arabic |
| 22 | `legislation_en` | character | 2048 | mix |  | the law or legislation issued by the ruler that imposes the collection of these fees & fines. english |
| 23 | `legislation_ar` | character | 2048 | mix |  | the law or legislation issued by the ruler that imposes the collection of these fees & fines. arabic |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
