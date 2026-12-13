# Visitors Demographics Data

<p dir="rtl" lang="ar">البيانات الديموغرافية للزوار</p>

Annual profile of visitors to Dubai by source market, with gender split, age-group shares and purpose of visit.

| | |
|---|---|
| Publisher | Dubai Department of Economy and Tourism |
| Kind | dataset |
| Theme on the portal | Population |
| Updated | yearly (as published: at source “Annually”; to the portal “Annually”) |
| Format stated | csv |
| Columns | 17 |
| Official page | [https://data.dubai/en/l/462874](https://data.dubai/en/l/462874) |
| API address | `https://apis.data.dubai/open/dtcm/dtcm_divs_visitors_demographics-open-api` (needs a key from the portal) |
| Dataset key | `dtcm_divs_visitors_demographics` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dtcm-general/dtcm_divs_visitors_demographics-open` (now opens the portal's home page) |
| First published | 2024-04-29 |

**The publisher's description, first sentence:**

> This dataset provides annual visitor demographic and trip-profile indicators for Dubai by source market, including gender distribution, age-group shares, visit purpose (leisure, business; meetings, incentives, conferences, and exhibitions (MICE); visiting friends and relatives (VFR); independent business), and length-of-stay measures.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `year` | nvarchar | 150 | english |  | identifier for time period i.e. 2016, 2017, 2018 etc. |
| 2 | `source_market` | nvarchar | 150 | english |  | identifier for the selected nationality group |
| 3 | `gender_male` | numeric | 10,2 | english |  | percentage answer for selected male visitors to dubai |
| 4 | `gender_female` | numeric | 10,2 | english |  | percentage answer for selected female visitors to dubai |
| 5 | `age_rank_18_24` | numeric | 10,2 | english |  | percentage answer for selected visitors between the age of 18 to 24 to dubai |
| 6 | `age_rank_25_34` | numeric | 10,2 | english |  | percentage answer for selected visitors between the age of 25 to 34 to dubai |
| 7 | `age_rank_35_44` | numeric | 10,2 | english |  | percentage answer for selected visitors between the age of 35 to 44 to dubai |
| 8 | `age_rank_45_54` | numeric | 10,2 | english |  | percentage answer for selected visitors between the age of 45 to 54 to dubai |
| 9 | `age_rank_55_65_and_above` | numeric | 10,2 | english |  | percentage answer for selected visitors between the age of 55 to 65+ to dubai |
| 10 | `length_of_stay_days` | numeric | 10,2 | english |  | percentage answer for length of stay in overall days by visitors to dubai |
| 11 | `length_of_stay_nights` | numeric | 10,2 | english |  | percentage answer for length of stay in nights by visitors to dubai |
| 12 | `length_of_stay_paid_accommodation` | numeric | 10,2 | english |  | percentage answer for length of stay in paid accommodation by visitors to dubai |
| 13 | `divs_visit_purpose_leisure` | numeric | 10,2 | english |  | percentage answer for purpose of visit of leisure visitors to dubai |
| 14 | `divs_visit_purpose_business` | numeric | 10,2 | english |  | percentage answer for purpose of visit of business visitors to dubai |
| 15 | `divs_visit_purpose_independent_business` | numeric | 10,2 | english |  | percentage answer for purpose of visit of independent business visitors to dubai |
| 16 | `divs_visit_purpose_mice` | numeric | 10,2 | english |  | percentage answer for purpose of visit of mice visitors to dubai [meeting/incentive/conference/exhibition (mice)] |
| 17 | `divs_visit_purpose_vfr` | numeric | 10,2 | english |  | percentage answer for purpose of visit of travellers visiting their friends and relatives in dubai |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
