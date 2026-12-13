# Housing Unit

<p dir="rtl" lang="ar">الوحدة السكنية</p>

Annual statistics on housing units by unit type, such as apartments and villas, with an identifier and the type name in English and Arabic.

| | |
|---|---|
| Publisher | Dubai Data and Statistics Establishment |
| Kind | dataset |
| Theme on the portal | Infrastructure |
| Updated | other (as published: at source “Other”; to the portal “Other”) |
| Format stated | CSV |
| Columns | 4 |
| Official page | [https://data.dubai/en/l/465105](https://data.dubai/en/l/465105) |
| API address | `https://apis.data.dubai/open/dsc/dsc_housing_unit-open-api` (needs a key from the portal) |
| Dataset key | `dsc_housing_unit` |
| Old Dubai Pulse address | `https://www.dubaipulse.gov.ae/data/dsc-statistics/dsc_housing_unit-open` (now opens the portal's home page) |
| First published | 2018-08-14 |

**The publisher's description, first sentence:**

> This dataset provides annual statistics on housing units in Dubai by unit type including apartments, villas, with identifiers and unit type names in both English and Arabic.

## Columns

As listed in the portal's data catalogue (`dubai_pulse_data_catalog_open`). Descriptions are quoted as published, typos included; known slips are in [NOTES.md](../../NOTES.md).

| # | Column | Type | Size | Language | Key | Description |
|---|---|---|---|---|---|---|
| 1 | `id` | number | 10 | mix | primary | auto number |
| 2 | `unittypeen` | text | 250 | mix |  | 1. apartment: is a housing unit consisting of one room or more and has its own facilities (bathroom  and/or toilette) with one door. the apartments are usually found within the buildings that are of one or several levels, or in the semi-multistory building, or in the industrial building or facilities.   2. villa: is a housing unit consisting of more than one room and has its own facilities with a fence wall. the  villa with all its annexes shall be considered as one building and one housing unit.  3. villa extension: a part of the villa (annex) that is occupied by a household that is different from the  household that is occupying the villa. if the annex has its own entrance, in this case it shall be considered as a housing unit. the allocation of the annex for the residence of the household’s service (or allocated to housemaid) shall not be considered as a different unit. as such, the villa and the annex shall be considered as one housing unit.  4. arabic house: the arabic house is considered one housing unit even if it was occupied by several  households. in case there were independent entrances for some of its parts, the housing units shall be independent from each other that are prepared for residence even if they were found vacant at the time of survey. in this case they shall constitute (a part of the arabic house).  5. part of arabic house: it shall be considered as a housing unit if it has an independent entrance and was  occupied by a household that is different fro |
| 3 | `unittypear` | text | 250 | mix |  | 1. apartment: is a housing unit consisting of one room or more and has its own facilities (bathroom  and/or toilette) with one door. the apartments are usually found within the buildings that are of one or several levels, or in the semi-multistory building, or in the industrial building or facilities.   2. villa: is a housing unit consisting of more than one room and has its own facilities with a fence wall. the  villa with all its annexes shall be considered as one building and one housing unit.  3. villa extension: a part of the villa (annex) that is occupied by a household that is different from the  household that is occupying the villa. if the annex has its own entrance, in this case it shall be considered as a housing unit. the allocation of the annex for the residence of the household’s service (or allocated to housemaid) shall not be considered as a different unit. as such, the villa and the annex shall be considered as one housing unit.  4. arabic house: the arabic house is considered one housing unit even if it was occupied by several  households. in case there were independent entrances for some of its parts, the housing units shall be independent from each other that are prepared for residence even if they were found vacant at the time of survey. in this case they shall constitute (a part of the arabic house).  5. part of arabic house: it shall be considered as a housing unit if it has an independent entrance and was  occupied by a household that is different fro |
| 4 | `year` | number | 4 | mix |  | year: it is the period of time reference data / time reference data. |

---

Part of the [Dubai open data catalogue](../../README.md) by [Taza](https://taza.ae/). [All datasets by publisher](../../datasets/README.md) · [Field guide to Dubai's property data](https://github.com/taza-ae/dubai-open-property-data) · [Taza research](https://taza.ae/research/)

Metadata from the [Dubai Data portal](https://data.dubai/), used under its Open Data Licence. Source: Taza (https://taza.ae), dubai-open-data-catalog, CC BY 4.0.
