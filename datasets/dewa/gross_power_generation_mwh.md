# Gross Power Generation in Megawatt-Hours

<p dir="rtl" lang="ar">إجمالي الطاقة المولدة بالميغاواط/ ساعة</p>

Monthly gross electricity generation in megawatt-hours by year, split across the named power stations and the combined total.

| | |
|---|---|
| Publisher | Dubai Electricity and Water Authority |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | yearly (as published: at source “Annually”; to the portal “Annually”) |
| Format stated | Text File |
| Columns | 12 |
| Official page | [https://data.dubai/en/l/464442](https://data.dubai/en/l/464442) |
| API address | `https://apis.data.dubai/open/dewa/dewa_gross_power_generation_mwh-open-api` (needs a key from the portal) |
| Dataset key | `dewa_gross_power_generation_mwh` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dewa-consumption/dewa_gross_power_generation_mwh-open` (now opens the portal's home page) |
| First published | 2019-06-18 |

**The publisher's description, first sentence:**

> This dataset provides monthly gross electricity generation in megawatt-hours (MWh) by year, disaggregated by Dubai Electricity and Water Authority (DEWA) power stations (D, E, G, H, K, L, M) and the Mohammed bin Rashid Al Maktoum Solar Park (DEWA and …

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `year` | number | 4 | english |  | power generation during the year for the station |
| 2 | `month` | char | 15 | english | primary | power generation during the month |
| 3 | `d_station` | number | 25 | english |  | power generation from  d station |
| 4 | `e_station` | number | 25 | english |  | power generation from e station |
| 5 | `g_station` | number | 25 | english |  | power generation from g station |
| 6 | `h_station` | number | 25 | english |  | power generation from h station |
| 7 | `k_station` | number | 25 | english |  | power generation from k station |
| 8 | `l_station` | number | 25 | english |  | power generation from  l station |
| 9 | `m_station` | number | 25 | english |  | power generation from m station |
| 10 | `mbr_solar_park_dewa` | number | 25 | english |  | power generation from  mbr solar park (dewa) |
| 11 | `mbr_solar_park_ipps` | number | 25 | english |  | power generation from  mbr solar park (ipps) |
| 12 | `total` | number | 25 | english |  | gross power generation during the month & year |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
