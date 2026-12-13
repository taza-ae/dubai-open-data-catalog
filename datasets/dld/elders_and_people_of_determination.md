# Elders and People of Determination

<p dir="rtl" lang="ar">كبار السن وذوو الهمم</p>

Monthly service statistics for elders and people of determination, with service name and location, ticket totals, average waiting time and target waiting time.

| | |
|---|---|
| Publisher | Dubai Land Department |
| Kind | dataset |
| Theme on the portal | Society |
| Updated | monthly (as published: at source “Monthly”; to the portal “Monthly”) |
| Format stated | N/A |
| Columns | 13 |
| Official page | [https://data.dubai/en/l/463333](https://data.dubai/en/l/463333) |
| API address | `https://apis.data.dubai/open/dld/dld_elders_and_people_of_determination-open-api` (needs a key from the portal) |
| Dataset key | `dld_elders_and_people_of_determination` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dld-records/dld_elders_and_people_of_determination-open` (now opens the portal's home page) |
| First published | 2019-05-29 |

**The publisher's description, first sentence:**

> This dataset, by Dubai Land Department (DLD), provides monthly service performance statistics for services delivered to elders and people of determination.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `service_year` | number | 4 | english |  | the year in which the service was provided |
| 2 | `service_month` | number | 2 | english |  | the month in which the service was provided |
| 3 | `service_name_ar` | varchar2 | 200 | english |  | service name in arabic |
| 4 | `service_name_en` | nvarchar2 | 200 | english |  | service name in english |
| 5 | `service_location_ar` | nvarchar2 | 300 | english |  | the location in which the service was provided( dld main bracnch , rt office ,… ) in arabic |
| 6 | `service_location_en` | nvarchar2 | 300 | english |  | the location in which the service was provided( dld main bracnch , rt office ,… ) in english |
| 7 | `total_no_of_tickets` | nvarchar2 | 10 | english |  | total no. of issued queue tickets |
| 8 | `average_wating_time` | varchar2 | 10 | english |  | average waiting time from the issuing time untill calling the customer |
| 9 | `target_waiting_time` | varchar2 | 10 | english |  | the maximum time allowed for letting the client wait till calling him/her |
| 10 | `percent_waiting_time_in_target` | numeric | 5 | english |  | the percentage of services provided within the allowed waiting time |
| 11 | `average_service_time` | varchar2 | 10 | english |  | average service time from the time the client was called until getting the output from the service |
| 12 | `target_service_time` | varchar2 | 10 | english |  | the maximum time allowed for serving the client once the service started |
| 13 | `percent_service_time_in_target` | numeric | 5 | english |  | the percentage of services provided within the allowed service time |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
