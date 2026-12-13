# Taxis and Number of Trips by Carrier Company - Monthly

<p dir="rtl" lang="ar">سيارات الأجرة وعدد الرحلات حسب شركة الناقل، شهرياً</p>

Monthly figures for each taxi carrier company, giving fleet size and the total number of passenger trips for each reporting date.

| | |
|---|---|
| Publisher | Roads and Transport Authority |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | daily (as published: at source “daily”; to the portal “monthly”) |
| Format stated | Text File |
| Columns | 4 |
| Official page | [https://data.dubai/en/l/469849](https://data.dubai/en/l/469849) |
| API address | `https://apis.data.dubai/open/rta/rta_taxis_and_number_of_trips_by_carrier_company_month-open-api` (needs a key from the portal) |
| Dataset key | `rta_taxis_and_number_of_trips_by_carrier_company_month` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/roads-and-cars/rta_taxis_and_number_of_trips_by_carrier_company_month-open` (now opens the portal's home page) |
| First published | 2019-10-03 |

**The publisher's description, first sentence:**

> This dataset provides monthly statistics on Dubai taxi operations, showing the number of active vehicles (fleet size) and total passenger trips for each taxi carrier company by reporting date.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `report_date` | date |  | mix |  | date of reporting |
| 2 | `fleet_name` | varchar | 200 | mix |  | name of operation company |
| 3 | `fleet_size` | numeric | 10 | mix |  | number of vehicles operating for the taxi operator in the month |
| 4 | `trips_num` | numeric | 10 | mix |  | number of trips in month for the taxi operator company |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
