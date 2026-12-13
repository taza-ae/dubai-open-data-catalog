# Hourly Departure Throughput at Dubai World Central (Al Maktoum International Airport)

<p dir="rtl" lang="ar">معدل إقلاع الطائرات من مطار آل مكتوم الدولي بدبي في الساعة</p>

Hourly count of aircraft departing from Dubai World Central, by day of month and hourly period.

| | |
|---|---|
| Publisher | Dubai Air Navigation Services |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | daily (as published: at source “Daily”; to the portal “Monthly”) |
| Format stated | N/A |
| Columns | 4 |
| Official page | [https://data.dubai/en/l/463188](https://data.dubai/en/l/463188) |
| API address | `https://apis.data.dubai/open/dans/dans_e_dwc_hourly_departure_throughput-open-api` (needs a key from the portal) |
| Dataset key | `dans_e_dwc_hourly_departure_throughput` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dans-airport/dans_e_dwc_hourly_departure_throughput-open` (now opens the portal's home page) |
| First published | 2025-01-17 |

**The publisher's description, first sentence:**

> This dataset provides hourly counts of departing aircrafts at Dubai World Central (Al Maktoum International Airport – DWC), organized by day of month and hourly time period.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `airport` | nstring | 3 | english |  | aiport for which the number is calculated |
| 2 | `day` | numeric | 2 | english |  | day |
| 3 | `period` | nstring | 5 | english |  | hourly period (ie 00-01, 01-02, etc) |
| 4 | `number` | numeric | 9 | english |  | number of aircraft |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
