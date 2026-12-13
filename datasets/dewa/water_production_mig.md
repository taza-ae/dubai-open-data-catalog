# Water Production in Million Imperial Gallons per Day

<p dir="rtl" lang="ar">معدل إنتاج المياه من محطات التحلية بوحدة مليون جالون إمبراطوري يومياً</p>

Monthly water production in million imperial gallons per day, by desalination station and reverse osmosis plant, with a monthly total for each year.

| | |
|---|---|
| Publisher | Dubai Electricity and Water Authority |
| Kind | dataset |
| Theme on the portal | Economic Sectors |
| Updated | yearly (as published: at source “Annually”; to the portal “Annually”) |
| Format stated | Text File |
| Columns | 11 |
| Official page | [https://data.dubai/en/l/470986](https://data.dubai/en/l/470986) |
| API address | `https://apis.data.dubai/open/dewa/dewa_water_production_mig-open-api` (needs a key from the portal) |
| Dataset key | `dewa_water_production_mig` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dewa-consumption/dewa_water_production_mig-open` (now opens the portal's home page) |
| First published | 2019-06-18 |

**The publisher's description, first sentence:**

> This dataset provides monthly water production figures (in million imperial gallons per day) from Dubai’s desalination facilities, broken down by station (D, E, G, K, L, M) and reverse osmosis plants, with a monthly total for each year.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `year` | number | 4 | english |  | water production during the year for the station |
| 2 | `month` | char | 15 | english | primary | water production during the month |
| 3 | `d_station` | number | 25 | english |  | water production from d station |
| 4 | `e_station` | number | 25 | english |  | water production from e station |
| 5 | `g_station` | number | 25 | english |  | water production from g station |
| 6 | `k_station` | number | 25 | english |  | water production from k station |
| 7 | `l_station` | number | 25 | english |  | water production from l station |
| 8 | `m_station` | number | 25 | english |  | water production from m station |
| 9 | `g_station_reverse_osmosis_plant` | number | 25 | english |  | water production from g station reverse osmosis plant |
| 10 | `palm_jumeirah_reverse_osmosis_plant` | number | 25 | english |  | water production from palm jumerah reverse osmosis plant |
| 11 | `total` | number | 25 | english |  | cumilative water production during the month & yea |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
