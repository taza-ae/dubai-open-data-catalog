# Notes on the portal's metadata

What we found while building the catalogue. The tables keep everything as the portal publishes it; corrections live here, not in the data.

## Column descriptions that name the wrong language

In these columns the name says one language and the description the other. As far as we can tell the name is right.

| Dataset | Column | Description as published |
|---|---|---|
| `dld.rent_contracts` | `area_name_ar` | community name in english  as per dubai municipality |
| `dld.rent_contracts` | `nearest_metro_en` | the nearest metro station to the property of the transaction in arabic |
| `dld.rent_contracts` | `nearest_mall_ar` | the nearest mall to the property of the transaction in english |
| `dld.transactions` | `trans_group_en` | high level group type of the transaction (sales , mortgages , gifts) in arabic |
| `dld.transactions` | `master_project_en` | master developer name in arabic |
| `dld.transactions` | `master_project_ar` | master developer name in english |
| `dm.building_floor_level_information` | `floor_type_english` | floor type - arabic like ground, mezzanine, roof service, typical floor |
| `dm.building_summary_information` | `building_type_arabic` | type of the building - english |
| `khda.hep_programs` | `specilization_ar` | the specialization name in english |

## Columns whose `language` field contradicts the name

14 columns ending in `_ar` are marked English, or ending in `_en` are marked Arabic:

| Dataset | Column | `language` |
|---|---|---|
| `ded.commerce_registry` | `commerce_register_type_desc_ar` | english |
| `dld.accredited_escrow_agents` | `escrow_agent_name_ar` | english |
| `dld.elders_and_people_of_determination` | `service_name_ar` | english |
| `dld.elders_and_people_of_determination` | `service_location_ar` | english |
| `dld.lkp_transaction_procedures` | `name_ar` | english |
| `dld.map_requests` | `request_source_ar` | english |
| `dld.real_estate_licenses` | `activity_name_ar` | english |
| `dld.rent_contracts` | `area_name_ar` | english |
| `dld.rent_contracts` | `area_name_en` | arabic |
| `dm.project_information` | `related_entity_name_ar` | english |
| `dsc.housing_units` | `unit_type_ar` | english |
| `khda.hep_programs` | `orderby_ar` | english |
| `khda.hep_programs` | `specilization_ar` | english |
| `khda.hep_programs` | `sp_orderby_ar` | english |

## Other features of the column catalogue

- 52 columns have no description, and 388 have a description that only repeats the column name.
- 36 columns have no `language`; the field also uses `mix`, `other` and `english / arabic`.
- Data types are spelled 22 ways (`nvarchar`, `numeric`, `nstring`, `number`, `varchar2`, `date`, `nvarchar2`, `decimal`, `text`, `varchar`, `datetime`, `string`, `int`, `character`, `time`, `char`, `timestamp`, `number and text`, `float`, `boolean`, `integer`, `clob`). They are kept as published; `nvarchar`, `nstring`, `varchar2` and `string` all mean text.
- `is_foreign_key` is published as `yes`, `y`, `no`, `n` or empty; `columns.csv` writes `yes`, `no` or empty. `is_primary_key` is `yes` or `no` as published.
- Typos are kept in the descriptions (for example `contrac` in `dld.rent_contracts.contract_start_date`) and in names (`specilization_ar`, `enterances`, `establisment`), because the names are what the files use.
- `dubai_culture.dubai_public_library_location` lists each column twice.
- The catalogue file is lower-cased throughout, so descriptions read without capitals.

## Datasets in the column catalogue without a page on the portal today

These appear in `dubai_pulse_data_catalog_open` but no current portal page has the same key, and we found no unambiguous match. Their columns are in `columns.csv` with an empty `portal_id`. Several have successors under a new name (the old Dubai Statistics Center indices are now Dubai Data and Statistics Establishment tables, often split by base year); search the portal by title.

| Catalogue name | Columns |
|---|---|
| `difc.licensed_activities_master` | 7 |
| `dsc.commercial_property_price_index` | 7 |
| `dsc.construction_cost_index_cci` | 7 |
| `dsc.consumer_price_index` | 8 |
| `dsc.gdp_quarterly` | 5 |
| `dsc.gross_domestic_product_at_constant_prices` | 7 |
| `dsc.gross_domestic_product_at_current_prices` | 7 |
| `dsc.inflation_rate` | 9 |
| `dsc.producer_price_index_ppi` | 9 |
| `dsc.residential_property_price_index` | 7 |
| `dtcm.e_permits_events` | 16 |
| `dtcm.e_ticketing_tickets` | 11 |
| `dtcm.hotel_establishment_performance` | 18 |
| `dtcm.overnight_visitors_by_source_market` | 4 |
| `dtcm.overseas_overall_monthly_report_fact` | 2 |
| `dubai_culture.dubai_public_library_location` | 28 |
| `khda.pub_schoolfees` | 10 |
| `rta.public_transport_trips_by_type_of_transport_monthly` | 4 |

`rta.public_transport_trips_by_type_of_transport_monthly` is a second copy, with the same four columns, of `rta.public_transport_trips_by_type_of_transport_month`, which does have a page.

## Update frequency

A dataset can carry three frequency fields: how often the source changes, how often it is sent to the portal, and (for statistics tables) how often it is released. They often disagree. For example:

| At source | To the portal | Datasets |
|---|---|---|
| Daily | Annually | 25 |
| Hourly | Annually | 22 |
| Daily | Monthly | 21 |
| RealTime | OnDemand | 15 |
| RealTime | Monthly | 15 |
| Others | Annually | 12 |

In 244 entries the first two differ. Some of the largest registers (the Dubai Land Department's transactions and rent contracts) say "Annually" to the portal although the portal showed them updated within the same week when we read the listing. `update_frequency` therefore takes the source frequency first, then the release frequency, then the portal one, and maps the wording to a short list (real time, hourly, daily, weekly, monthly, quarterly, half-yearly, yearly, when changed, other). "SFTP - PULL" and "Others" are not frequencies and are skipped when another field has one.

## Old Dubai Pulse addresses without a match

49 old dataset keys have no unambiguous page on the portal today. Some moved under a new key we could not tie with confidence; for others (third-party price feeds, the Chamber of Commerce certificates, several DEWA consumption series) we found no page on the portal:

`chamber_dcci_ata_carnet`, `chamber_dcci_certificate_of_origin`, `courts_advocate_offices`, `customs_prohibition_and_restriction`, `dewa_electricity_consumption`, `dewa_electricity_new_connection`, `dewa_electricity_smart_meter`, `dewa_peak_demand_mw`, `dewa_shams_dubai`, `dewa_water_consumption`, `dewa_water_new_connection`, `dewa_water_smart_meter`, `difc_licensed_activities_master`, `dm_animal_registration`, `dp_esaad_offers`, `dsc_birth_death`, `dsc_commercial_property_price_index`, `dsc_construction_cost_index_cci`, `dsc_consumer_price_index`, `dsc_direct_investment`, `dsc_economic_indicators`, `dsc_gdp_quarterly`, `dsc_gross_domestic_product_at_constant_prices`, `dsc_gross_domestic_product_at_current_prices`, `dsc_inflation_rate`, `dsc_other_foreign_investments`, `dsc_portfolio_investments`, `dsc_producer_price_index_ppi`, `dsc_visitors`, `dtcm_e_permits_events`, `dtcm_e_ticketing_tickets`, `dtcm_hotel_establishment_performance`, `dtcm_overnight_visitors_by_source_market`, `dtcm_overseas_overall_monthly_report_fact`, `dubai_culture_dubai_public_library_location`, `dubai_sports_council_sportsacademies`, `dubai_sports_council_sportscalendar`, `khda_higher_education_institutions_in_free_zones`, `khda_private_schools_erc`, `khda_private_schools_in_dubai`, `khda_private_training_institutes_in_dubai`, `rta_bus_stations`, `rta_car_registration`, `smartdubai_gender`, `smartdubai_marital_status`, `smartdubai_nationality`, `tec_government_entities_open`, `yahoo_finance_gold_price`, `yahoo_finance_oil_price`

Old addresses also appeared under `/data/allresource/<group>/<key>-open`; they map the same way. Only addresses the Internet Archive has seen are listed, so a Pulse address can be missing even if its dataset is here: look up its key (the part before `-open`) in `catalog.csv`.

## Not included

- Contact names, phone numbers and e-mail addresses that the portal shows on statistics tables.
- View and download counts, and the portal's AI prompts.
- The one entry of the listing that the portal marks Sensitive and hides from users.
