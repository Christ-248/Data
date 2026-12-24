# Data dictionary

## Conventions

- Unless explicitly stated otherwise, CSV files are comma-delimited UTF-8. `RTE_ODRE_2022_2023.csv` is semicolon-delimited.
- `UTC` and fields containing `UTC` use Coordinated Universal Time. Native provider timestamps and resolution codes remain documented in the acquisition QC outputs.
- Blank cells do not mean zero. Eurostat `value` is parsed from `source_cell`; source flags are retained separately.
- `BZN` denotes bidding-zone area-type membership in the supplied scripts. Observed topology is not equivalent to an approved model boundary.
- Files labelled candidate or `NOT_FROZEN` are exploratory and must not be treated as final scientific inputs.
- For Ember fields not separately defined below, use the supplied Ember methodology and provider definitions.

## File inventory and schemas

### `acquisition_evidence/manifests/acquisition_manifest.csv`

Identity, version, temporal coverage, missingness, estimated-hour statistics, size, and SHA-256 for six restricted Electricity Maps files. Raw files are not staged.

Rows: **6** (excluding header). Columns: **15**.

| Column | Definition |
|---|---|
| `zone` | Area code (FR, CZ, or PL). |
| `year` | Calendar year. |
| `rows` | Number of records in the indicated file/source member. |
| `unique_UTC_hours` | Count of distinct UTC hourly timestamps. |
| `missing_UTC_hours` | Missing UTC hourly timestamps relative to the expected calendar year. |
| `missing_lifecycle` | Missing lifecycle-intensity values. |
| `missing_direct` | Missing direct-intensity values. |
| `estimated_hours` | Hours flagged as estimated by the provider. |
| `estimated_percent` | Estimated hours as a percentage of all hours. |
| `estimation_methods` | Provider estimation-method labels. |
| `source_labels` | Provider/source labels retained from acquisition. |
| `filename` | Original source filename. |
| `bytes` | File size in bytes. |
| `sha256` | SHA-256 hexadecimal digest. |
| `version` | Provider/source snapshot version. |

### `acquisition_evidence/qc/annual_acquisition_summary.csv`

Annual counts and byte totals from the ENTSO-E acquisition audit by dataset role.

Rows: **6** (excluding header). Columns: **7**.

| Column | Definition |
|---|---|
| `year` | Calendar year. |
| `dataset` | Acquisition role: generation, load, or physical_flows. |
| `files` | Number of monthly source members. |
| `rows` | Number of records in the indicated file/source member. |
| `bzn_rows` | Rows whose area type contains BZN. |
| `blank_primary_quantity_rows` | Rows with blank primary MW quantity. |
| `uncompressed_bytes` | Total uncompressed member size in bytes. |

### `acquisition_evidence/qc/archive_manifest.csv`

Six ENTSO-E source archives, acquisition dates, sizes, SHA-256 values, CRC status, and member counts. Archives themselves are absent.

Rows: **6** (excluding header). Columns: **7**.

| Column | Definition |
|---|---|
| `archive` | Source ZIP filename. |
| `archive_bytes` | ZIP size in bytes. |
| `sha256` | SHA-256 hexadecimal digest. |
| `crc_test` | ZIP CRC integrity-test result. |
| `members` | Number of ZIP members. |
| `acquisition_date` | Date the source was acquired. |
| `source` | Source URL or provider query. |

### `acquisition_evidence/scripts/audit_acquisition.py`

Supplied ENTSO-E acquisition QC script. Requires local ZIPs, pandas, and numpy; does not make scientific-admission decisions.

### `acquisition_evidence/scripts/build_support_tables.py`

Supplied support-table builder for Eurostat, Ember, EIC, and observed topology; does not generate final model intensities or gates.

### `acquisition_evidence/candidates/candidate_10zone_incident_edges_NOT_FROZEN.csv`

Candidate directed edges for screening a possible ten-zone scope. Not an approved network boundary or final model input.

Rows: **154** (excluding header). Columns: **11**.

| Column | Definition |
|---|---|
| `year` | Calendar year. |
| `edge` | Directed edge identifier. |
| `scope` | Screening or voltage scope. |
| `external_node` | Candidate external node identifier. |
| `series_id` | Source series identifier. |
| `reverse_present` | Whether the reverse edge is observed. |
| `raw_hours` | Hours in the raw-aligned candidate. |
| `post6_hours` | Hours after six-hour candidate treatment. |
| `observed_MWh` | Observed energy in MWh. |
| `alias_status` | Alias review status. |
| `freeze_status` | Scientific-input freeze status. |

### `acquisition_evidence/qc/ember_country_annual_generation_intensity_candidates.csv`

Source-reported Ember national generation-based lifecycle GWP100 intensity candidates. Not hourly or consumption-based factors.

Rows: **626** (excluding header). Columns: **7**.

| Column | Definition |
|---|---|
| `Area` | Ember area name. |
| `ISO 3 code` | ISO three-letter area code. |
| `Year` | Ember source year. |
| `Generation (TWh)` | Generation in terawatt-hours. |
| `Emissions (MtCO2e)` | Emissions in MtCO2e. |
| `Emissions intensity (gCO2e/kWh)` | Source-reported intensity in gCO2e/kWh. |
| `boundary` | Boundary interpretation supplied by the processing script. |

### `acquisition_evidence/qc/ember_country_source_data_2021-2023.csv`

Ember source rows for 2021–2023 with nonmissing ISO3 codes, used to build support tables.

Rows: **10,444** (excluding header). Columns: **24**.

| Column | Definition |
|---|---|
| `Area` | Ember area name. |
| `ISO 3 code` | ISO three-letter area code. |
| `Year` | Ember source year. |
| `Area type` | Provider/source field; consult the originating methodology and file-level description. |
| `Electricity source` | Provider/source field; consult the originating methodology and file-level description. |
| `Is aggregated source` | Provider/source field; consult the originating methodology and file-level description. |
| `Generation (TWh)` | Generation in terawatt-hours. |
| `Generation YoY change (TWh)` | Provider/source field; consult the originating methodology and file-level description. |
| `Generation YoY change (%)` | Provider/source field; consult the originating methodology and file-level description. |
| `Share of generation (%)` | Provider/source field; consult the originating methodology and file-level description. |
| `Share of generation YoY change (% points)` | Provider/source field; consult the originating methodology and file-level description. |
| `Capacity (GW)` | Provider/source field; consult the originating methodology and file-level description. |
| `Emissions (MtCO2e)` | Emissions in MtCO2e. |
| `Emissions YoY change (MtCO2e)` | Provider/source field; consult the originating methodology and file-level description. |
| `Emissions YoY change (%)` | Provider/source field; consult the originating methodology and file-level description. |
| `Share of emissions (%)` | Provider/source field; consult the originating methodology and file-level description. |
| `Emissions intensity (gCO2e/kWh)` | Source-reported intensity in gCO2e/kWh. |
| `Continent` | Provider/source field; consult the originating methodology and file-level description. |
| `Ember region` | Provider/source field; consult the originating methodology and file-level description. |
| `EU member` | Provider/source field; consult the originating methodology and file-level description. |
| `OECD member` | Provider/source field; consult the originating methodology and file-level description. |
| `G20 member` | Provider/source field; consult the originating methodology and file-level description. |
| `G7 member` | Provider/source field; consult the originating methodology and file-level description. |
| `ASEAN member` | Provider/source field; consult the originating methodology and file-level description. |

### `acquisition_evidence/support/Ember_electricity_data_methodology.pdf`

Provider methodology companion for the Ember source snapshot.

### `acquisition_evidence/support/Ember_yearly_electricity_global.csv`

Full supplied Ember yearly source snapshot. Provider definitions and flags apply.

Rows: **104,169** (excluding header). Columns: **24**.

| Column | Definition |
|---|---|
| `Area` | Ember area name. |
| `ISO 3 code` | ISO three-letter area code. |
| `Year` | Ember source year. |
| `Area type` | Provider/source field; consult the originating methodology and file-level description. |
| `Electricity source` | Provider/source field; consult the originating methodology and file-level description. |
| `Is aggregated source` | Provider/source field; consult the originating methodology and file-level description. |
| `Generation (TWh)` | Generation in terawatt-hours. |
| `Generation YoY change (TWh)` | Provider/source field; consult the originating methodology and file-level description. |
| `Generation YoY change (%)` | Provider/source field; consult the originating methodology and file-level description. |
| `Share of generation (%)` | Provider/source field; consult the originating methodology and file-level description. |
| `Share of generation YoY change (% points)` | Provider/source field; consult the originating methodology and file-level description. |
| `Capacity (GW)` | Provider/source field; consult the originating methodology and file-level description. |
| `Emissions (MtCO2e)` | Emissions in MtCO2e. |
| `Emissions YoY change (MtCO2e)` | Provider/source field; consult the originating methodology and file-level description. |
| `Emissions YoY change (%)` | Provider/source field; consult the originating methodology and file-level description. |
| `Share of emissions (%)` | Provider/source field; consult the originating methodology and file-level description. |
| `Emissions intensity (gCO2e/kWh)` | Source-reported intensity in gCO2e/kWh. |
| `Continent` | Provider/source field; consult the originating methodology and file-level description. |
| `Ember region` | Provider/source field; consult the originating methodology and file-level description. |
| `EU member` | Provider/source field; consult the originating methodology and file-level description. |
| `OECD member` | Provider/source field; consult the originating methodology and file-level description. |
| `G20 member` | Provider/source field; consult the originating methodology and file-level description. |
| `G7 member` | Provider/source field; consult the originating methodology and file-level description. |
| `ASEAN member` | Provider/source field; consult the originating methodology and file-level description. |

### `acquisition_evidence/qc/eurostat_annual_electricity_balance_2021-2023.csv`

Long-format Eurostat annual electricity-balance cells for 2021–2023, preserving source text and flags.

Rows: **8,007** (excluding header). Columns: **9**.

| Column | Definition |
|---|---|
| `freq` | Eurostat frequency code. |
| `balance_code` | Eurostat energy-balance code. |
| `siec` | Eurostat energy-product code. |
| `unit` | Source unit. |
| `geo` | Eurostat geographic code. |
| `period` | Annual or monthly source period. |
| `source_cell` | Original source cell, including any flag. |
| `value` | Numeric value parsed from `source_cell`; missing source values remain missing. |
| `flag` | Eurostat flag stripped from the numeric value. |

### `acquisition_evidence/qc/eurostat_annual_pumped_storage_inputs_source_GWh.csv`

Annual pure and mixed pumped-storage input rows selected from Eurostat.

Rows: **258** (excluding header). Columns: **9**.

| Column | Definition |
|---|---|
| `freq` | Eurostat frequency code. |
| `balance_code` | Eurostat energy-balance code. |
| `siec` | Eurostat energy-product code. |
| `unit` | Source unit. |
| `geo` | Eurostat geographic code. |
| `period` | Annual or monthly source period. |
| `source_cell` | Original source cell, including any flag. |
| `value` | Numeric value parsed from `source_cell`; missing source values remain missing. |
| `flag` | Eurostat flag stripped from the numeric value. |

### `acquisition_evidence/qc/eurostat_monthly_electricity_balance_2021-2023.csv`

Long-format Eurostat monthly electricity-balance cells for 2021–2023, preserving source text and flags.

Rows: **10,080** (excluding header). Columns: **9**.

| Column | Definition |
|---|---|
| `freq` | Eurostat frequency code. |
| `balance_code` | Eurostat energy-balance code. |
| `siec` | Eurostat energy-product code. |
| `unit` | Source unit. |
| `geo` | Eurostat geographic code. |
| `period` | Annual or monthly source period. |
| `source_cell` | Original source cell, including any flag. |
| `value` | Numeric value parsed from `source_cell`; missing source values remain missing. |
| `flag` | Eurostat flag stripped from the numeric value. |

### `acquisition_evidence/qc/eurostat_monthly_pumped_storage_inputs_source_GWh.csv`

Monthly pumped-storage input rows selected from Eurostat.

Rows: **1,440** (excluding header). Columns: **9**.

| Column | Definition |
|---|---|
| `freq` | Eurostat frequency code. |
| `balance_code` | Eurostat energy-balance code. |
| `siec` | Eurostat energy-product code. |
| `unit` | Source unit. |
| `geo` | Eurostat geographic code. |
| `period` | Annual or monthly source period. |
| `source_cell` | Original source cell, including any flag. |
| `value` | Numeric value parsed from `source_cell`; missing source values remain missing. |
| `flag` | Eurostat flag stripped from the numeric value. |

### `acquisition_evidence/candidates/external_boundary_intensity_candidates_NOT_FROZEN.csv`

External-country/alias screening candidates joined to Ember descriptors. Not boundary decisions or approved external factors.

Rows: **36** (excluding header). Columns: **10**.

| Column | Definition |
|---|---|
| `year` | Calendar year. |
| `EIC` | Energy Identification Code. |
| `map_code` | ENTSO-E map code. |
| `country_iso3_for_screening` | Candidate ISO3 mapping for screening, not automatic factor substitution. |
| `interpretation` | Candidate interpretation/review note. |
| `Area` | Ember area name. |
| `Generation (TWh)` | Generation in terawatt-hours. |
| `Emissions (MtCO2e)` | Emissions in MtCO2e. |
| `Emissions intensity (gCO2e/kWh)` | Source-reported intensity in gCO2e/kWh. |
| `boundary` | Boundary interpretation supplied by the processing script. |

### `acquisition_evidence/candidates/factor_scenario_vectors_NOT_FROZEN.csv`

Candidate production-type factor vectors and alternatives. All rows remain CANDIDATE; alternatives are not uncertainty bounds or harmonized inventories.

Rows: **20** (excluding header). Columns: **9**.

| Column | Definition |
|---|---|
| `psr` | Production-type identifier. |
| `label` | Production-type label. |
| `original_gCO2e_kWh` | Original candidate factor in gCO2e/kWh. |
| `proposed_completion_gCO2e_kWh` | Proposed completion factor in gCO2e/kWh; not automatically approved. |
| `alternative_Claussetal2019_gCO2e_kWh` | Alternative published technology proxy in gCO2e/kWh; different boundaries may apply. |
| `completion_note` | Provenance/assumption for completion. |
| `alternative_note` | Alternative-factor caveat. |
| `alternative_reference` | Alternative-factor source. |
| `approval_status` | Candidate approval warning. |

### `acquisition_evidence/qc/monthly_data_manifest.csv`

Detailed QC for 72 ENTSO-E monthly generation/load/physical-flow members, including timestamps, resolutions, blanks, schemas, and hashes.

Rows: **72** (excluding header). Columns: **20**.

| Column | Definition |
|---|---|
| `dataset` | Acquisition role: generation, load, or physical_flows. |
| `year` | Calendar year. |
| `month` | Calendar month number. |
| `member` | Monthly CSV member name. |
| `archive` | Source ZIP filename. |
| `archive_sha256` | SHA-256 of the containing archive. |
| `member_crc32` | CRC32 recorded for the member. |
| `member_uncompressed_bytes` | Member uncompressed bytes. |
| `member_compressed_bytes` | Member compressed bytes. |
| `observed_last_update` | Provider revision timestamp recorded by the audit script. |
| `rows` | Number of records in the indicated file/source member. |
| `bzn_rows` | Rows whose area type contains BZN. |
| `blank_primary_quantity_rows` | Rows with blank primary MW quantity. |
| `blank_consumption_rows` | Generation rows with blank ActualConsumption[MW]. |
| `utc_first` | First observed UTC timestamp. |
| `utc_last` | Last observed UTC timestamp. |
| `expected_utc_hours` | Calendar hours in the month. |
| `resolutions` | Observed native resolution codes. |
| `out_of_month_rows` | Rows outside the member's nominal month. |
| `schema` | Source column names. |

### `acquisition_evidence/qc/observed_annual_directed_edges_all_area_types.csv`

Annual aggregation of observed directed ENTSO-E physical-flow edges across all area types. Observed topology only.

Rows: **736** (excluding header). Columns: **13**.

| Column | Definition |
|---|---|
| `year` | Calendar year. |
| `OutAreaCode` | Outgoing area EIC. |
| `OutAreaMapCode` | Outgoing area map code. |
| `OutAreaDisplayName` | Outgoing area display name. |
| `OutAreaTypeCode` | Outgoing area type code. |
| `InAreaCode` | Incoming area EIC. |
| `InAreaMapCode` | Incoming area map code. |
| `InAreaDisplayName` | Incoming area display name. |
| `InAreaTypeCode` | Incoming area type code. |
| `months_observed` | Number of months with the observed edge. |
| `native_rows` | Rows in native source resolution. |
| `positive_rows` | Rows with positive directed flow. |
| `blank_rows` | Rows with blank primary quantity. |

### `acquisition_evidence/qc/observed_bzn_node_registry_reconciliation.csv`

Observed BZN nodes reconciled with generation/load presence and the current EIC registry snapshot. Not retrospective topology confirmation.

Rows: **128** (excluding header). Columns: **9**.

| Column | Definition |
|---|---|
| `EIC` | Energy Identification Code. |
| `map_code` | ENTSO-E map code. |
| `year` | Calendar year. |
| `observed_generation_series` | Whether generation was observed for the node. |
| `observed_load_series` | Whether load was observed for the node. |
| `needs_alias_or_external_boundary_review` | Whether generation/load presence requires review. |
| `present_in_current_eic_registry` | Whether EIC occurs in the current registry snapshot. |
| `source_display_names` | Display names captured from the source registry. |
| `registry_date` | Registry snapshot date. |

### `acquisition_evidence/qc/observed_monthly_directed_edges_all_area_types.csv`

Monthly observed directed physical-flow edge inventory across all area types.

Rows: **8,624** (excluding header). Columns: **13**.

| Column | Definition |
|---|---|
| `OutAreaCode` | Outgoing area EIC. |
| `OutAreaMapCode` | Outgoing area map code. |
| `OutAreaDisplayName` | Outgoing area display name. |
| `OutAreaTypeCode` | Outgoing area type code. |
| `InAreaCode` | Incoming area EIC. |
| `InAreaMapCode` | Incoming area map code. |
| `InAreaDisplayName` | Incoming area display name. |
| `InAreaTypeCode` | Incoming area type code. |
| `native_rows` | Rows in native source resolution. |
| `positive_rows` | Rows with positive directed flow. |
| `blank_rows` | Rows with blank primary quantity. |
| `year` | Calendar year. |
| `month` | Calendar month number. |

### `acquisition_evidence/qc/observed_monthly_node_inventory.csv`

Monthly ENTSO-E generation/load node inventory with native and blank-row counts.

Rows: **3,026** (excluding header). Columns: **9**.

| Column | Definition |
|---|---|
| `AreaCode` | Node area EIC. |
| `AreaMapCode` | Node area map code. |
| `AreaDisplayName` | Node area display name. |
| `AreaTypeCode` | Node area type code. |
| `native_rows` | Rows in native source resolution. |
| `blank_rows` | Rows with blank primary quantity. |
| `year` | Calendar year. |
| `month` | Calendar month number. |
| `dataset` | Acquisition role: generation, load, or physical_flows. |

### `acquisition_evidence/qc/official_eic_registry_snapshot.csv`

Current EIC registry capture dated 2026-09-21 in the supplied processing script; not a retrospective 2022–2023 registry.

Rows: **119** (excluding header). Columns: **3**.

| Column | Definition |
|---|---|
| `EIC` | Energy Identification Code. |
| `source_display_names` | Display names captured from the source registry. |
| `registry_date` | Registry snapshot date. |

### `acquisition_evidence/reference/PL_CZ_voltage_boundary.csv`

Comparison of PSE annual net-import totals and ENTSO-E net flows by voltage scope; supports voltage-boundary diagnosis.

Rows: **6** (excluding header). Columns: **5**.

| Column | Definition |
|---|---|
| `year` | Calendar year. |
| `scope` | Screening or voltage scope. |
| `annual_net_import_MWh` | Annual PSE net import in MWh under the stated scope/sign convention. |
| `entsoe_net_MWh` | ENTSO-E annual net flow in MWh under the study convention. |
| `difference_MWh` | `annual_net_import_MWh` minus `entsoe_net_MWh`. |

### `acquisition_evidence/derived_hourly/PL_pumping_UTC_candidate_6h.csv`

Candidate Polish hourly pumping series after six-hour treatment, with imputation flag. Not a final approved input.

Rows: **17,520** (excluding header). Columns: **4**.

| Column | Definition |
|---|---|
| `UTC` | UTC timestamp. |
| `charge_MWh` | Charging/pumping energy in MWh. |
| `production_MWh` | Production energy in MWh. |
| `imputed` | Imputation indicator. |

### `acquisition_evidence/derived_hourly/PL_pumping_UTC_candidate_raw.csv`

Raw-aligned candidate Polish hourly pumping table before the six-hour treatment; derivation code is not supplied.

Rows: **17,520** (excluding header). Columns: **3**.

| Column | Definition |
|---|---|
| `UTC` | UTC timestamp. |
| `charge_MWh` | Charging/pumping energy in MWh. |
| `production_MWh` | Production energy in MWh. |

### `results_preliminary/preliminary_hourly_comparison.csv`

Thirty-two preliminary comparison rows. Intensity/bias/MAE/RMSE fields are in gCO2e/kWh; correlation is dimensionless; enclosure is percent. Not complete final results.

Rows: **32** (excluding header). Columns: **19**.

| Column | Definition |
|---|---|
| `zone` | Area code (FR, CZ, or PL). |
| `year` | Calendar year. |
| `network` | Network/boundary variant identifier. |
| `inventory` | Inventory variant identifier. |
| `subset` | Hour-selection mask. |
| `hours` | Number of hours used in the comparison. |
| `EM_estimated_hours` | Electricity Maps estimated hours in the comparison. |
| `EM_lifecycle_unweighted` | Unweighted Electricity Maps lifecycle intensity, gCO2e/kWh. |
| `EM_lifecycle_R6_load_weighted` | R6-load-weighted Electricity Maps lifecycle intensity, gCO2e/kWh. |
| `R6_conditional_R6_load_weighted` | R6-load-weighted conditional-model intensity, gCO2e/kWh. |
| `R6_production_R6_load_weighted` | R6-load-weighted production-model intensity, gCO2e/kWh. |
| `R6_conditional_minus_EM_weighted` | Conditional minus Electricity Maps weighted intensity, gCO2e/kWh. |
| `R6_conditional_minus_EM_bias` | Hourly conditional-minus-EM bias, gCO2e/kWh. |
| `R6_conditional_MAE` | Conditional-model MAE against EM, gCO2e/kWh. |
| `R6_conditional_RMSE` | Conditional-model RMSE against EM, gCO2e/kWh. |
| `R6_conditional_r` | Pearson correlation between conditional model and EM. |
| `R6_production_MAE` | Production-model MAE against EM, gCO2e/kWh. |
| `R6_production_RMSE` | Production-model RMSE against EM, gCO2e/kWh. |
| `EM_within_conditional_enclosure_pct` | Percentage of EM values within the conditional enclosure. |

### `acquisition_evidence/qc/prior_year_2021_national_system_descriptors.csv`

Prior-year Ember descriptors for screening; explicitly not a frozen sample-selection decision.

Rows: **209** (excluding header). Columns: **12**.

| Column | Definition |
|---|---|
| `Area` | Ember area name. |
| `ISO 3 code` | ISO three-letter area code. |
| `Demand` | Ember demand value; see provider units/definitions. |
| `Fossil` | Ember fossil generation (TWh). |
| `Net imports` | Ember net imports (TWh). |
| `Nuclear` | Ember nuclear generation (TWh). |
| `Renewables` | Ember renewable generation (TWh). |
| `Total generation` | Ember total generation (TWh). |
| `renewable_share_pct` | 100 × renewables / total generation. |
| `fossil_share_pct` | 100 × fossil / total generation. |
| `nuclear_share_pct` | 100 × nuclear / total generation. |
| `net_import_share_of_demand_pct` | 100 × net imports / demand. |

### `acquisition_evidence/qc/pumped_storage_annual_monthly_reconciliation_reference.csv`

Annual pure-plus-mixed pumping totals compared with complete 12-month sums by geography and year.

Rows: **129** (excluding header). Columns: **9**.

| Column | Definition |
|---|---|
| `geo` | Eurostat geographic code. |
| `period` | Annual or monthly source period. |
| `unit` | Source unit. |
| `TI_EHG_EPS_MIX` | Annual mixed pumped-storage input value in the source unit. |
| `TI_EHG_EPS_PURE` | Annual pure pumped-storage input value in the source unit. |
| `annual_pumping_GWh` | Pure plus mixed annual pumping total when both values exist. |
| `months_reported` | Count of reported monthly values. |
| `monthly_sum_GWh` | Annual sum only when 12 monthly values are present. |
| `monthly_minus_annual_GWh` | Monthly sum minus annual pumping total. |

### `acquisition_evidence/reference/pumped_storage_efficiency_scenarios.csv`

Proposed round-trip efficiencies of 0.70, 0.80, and 0.87. Scenario assumptions, not measured zonal efficiencies.

Rows: **3** (excluding header). Columns: **5**.

| Column | Definition |
|---|---|
| `scenario` | Sensitivity-scenario identifier. |
| `round_trip_efficiency` | Assumed pumped-storage round-trip efficiency (fraction). |
| `loss_fraction` | One minus round-trip efficiency. |
| `interpretation` | Candidate interpretation/review note. |
| `source_url` | Provider or reference URL. |

### `acquisition_evidence/manifests/raw_evidence_manifest.csv`

Provenance for 43 raw evidence files: original paths, sizes, hashes, source URLs, licence notes, and retrieval dates. Only RTE raw CSV is staged.

Rows: **43** (excluding header). Columns: **6**.

| Column | Definition |
|---|---|
| `path` | Original evidence path retained as provenance. |
| `bytes` | File size in bytes. |
| `sha256` | SHA-256 hexadecimal digest. |
| `source` | Source URL or provider query. |
| `license_note` | Source licence/attribution note supplied by the authors. |
| `retrieved_date` | Source retrieval date. |

### `acquisition_evidence/raw_evidence/RTE_ODRE_2022_2023.csv`

Supplied RTE/ODRE raw national eco2mix export for 2022–2023. Semicolon-delimited; source field names are French. Redistribution review is required.

Rows: **70,080** (excluding header). Columns: **37**.

| Column | Definition |
|---|---|
| `perimetre` | Provider/source field; consult the originating methodology and file-level description. |
| `nature` | Provider/source field; consult the originating methodology and file-level description. |
| `date` | Provider/source field; consult the originating methodology and file-level description. |
| `heure` | Provider/source field; consult the originating methodology and file-level description. |
| `date_heure` | Provider/source field; consult the originating methodology and file-level description. |
| `consommation` | Provider/source field; consult the originating methodology and file-level description. |
| `prevision_j1` | Provider/source field; consult the originating methodology and file-level description. |
| `prevision_j` | Provider/source field; consult the originating methodology and file-level description. |
| `fioul` | Provider/source field; consult the originating methodology and file-level description. |
| `charbon` | Provider/source field; consult the originating methodology and file-level description. |
| `gaz` | Provider/source field; consult the originating methodology and file-level description. |
| `nucleaire` | Provider/source field; consult the originating methodology and file-level description. |
| `eolien` | Provider/source field; consult the originating methodology and file-level description. |
| `solaire` | Provider/source field; consult the originating methodology and file-level description. |
| `hydraulique` | Provider/source field; consult the originating methodology and file-level description. |
| `pompage` | Provider/source field; consult the originating methodology and file-level description. |
| `bioenergies` | Provider/source field; consult the originating methodology and file-level description. |
| `ech_physiques` | Provider/source field; consult the originating methodology and file-level description. |
| `taux_co2` | Provider/source field; consult the originating methodology and file-level description. |
| `ech_comm_angleterre` | Provider/source field; consult the originating methodology and file-level description. |
| `ech_comm_espagne` | Provider/source field; consult the originating methodology and file-level description. |
| `ech_comm_italie` | Provider/source field; consult the originating methodology and file-level description. |
| `ech_comm_suisse` | Provider/source field; consult the originating methodology and file-level description. |
| `ech_comm_allemagne_belgique` | Provider/source field; consult the originating methodology and file-level description. |
| `fioul_tac` | Provider/source field; consult the originating methodology and file-level description. |
| `fioul_cogen` | Provider/source field; consult the originating methodology and file-level description. |
| `fioul_autres` | Provider/source field; consult the originating methodology and file-level description. |
| `gaz_tac` | Provider/source field; consult the originating methodology and file-level description. |
| `gaz_cogen` | Provider/source field; consult the originating methodology and file-level description. |
| `gaz_ccg` | Provider/source field; consult the originating methodology and file-level description. |
| `gaz_autres` | Provider/source field; consult the originating methodology and file-level description. |
| `hydraulique_fil_eau_eclusee` | Provider/source field; consult the originating methodology and file-level description. |
| `hydraulique_lacs` | Provider/source field; consult the originating methodology and file-level description. |
| `hydraulique_step_turbinage` | Provider/source field; consult the originating methodology and file-level description. |
| `bioenergies_dechets` | Provider/source field; consult the originating methodology and file-level description. |
| `bioenergies_biomasse` | Provider/source field; consult the originating methodology and file-level description. |
| `bioenergies_biogaz` | Provider/source field; consult the originating methodology and file-level description. |

### `acquisition_evidence/derived_hourly/rte_odre_hourly_candidate_MWh.csv`

Candidate hourly RTE/ODRE table with imputation flag. Derivation script is not supplied.

Rows: **17,520** (excluding header). Columns: **14**.

| Column | Definition |
|---|---|
| `UTC` | UTC timestamp. |
| `consommation` | Provider/source field; consult the originating methodology and file-level description. |
| `fioul` | Provider/source field; consult the originating methodology and file-level description. |
| `charbon` | Provider/source field; consult the originating methodology and file-level description. |
| `gaz` | Provider/source field; consult the originating methodology and file-level description. |
| `nucleaire` | Provider/source field; consult the originating methodology and file-level description. |
| `eolien` | Provider/source field; consult the originating methodology and file-level description. |
| `solaire` | Provider/source field; consult the originating methodology and file-level description. |
| `hydraulique` | Provider/source field; consult the originating methodology and file-level description. |
| `pompage` | Provider/source field; consult the originating methodology and file-level description. |
| `bioenergies` | Provider/source field; consult the originating methodology and file-level description. |
| `ech_physiques` | Provider/source field; consult the originating methodology and file-level description. |
| `hydraulique_step_turbinage` | Provider/source field; consult the originating methodology and file-level description. |
| `imputed_hour` | Hour-level imputation indicator. |

### `acquisition_evidence/derived_hourly/rte_odre_hourly_raw_MWh.csv`

Raw-aligned hourly RTE/ODRE table without the candidate imputation flag; not the original raw export.

Rows: **17,520** (excluding header). Columns: **13**.

| Column | Definition |
|---|---|
| `UTC` | UTC timestamp. |
| `consommation` | Provider/source field; consult the originating methodology and file-level description. |
| `fioul` | Provider/source field; consult the originating methodology and file-level description. |
| `charbon` | Provider/source field; consult the originating methodology and file-level description. |
| `gaz` | Provider/source field; consult the originating methodology and file-level description. |
| `nucleaire` | Provider/source field; consult the originating methodology and file-level description. |
| `eolien` | Provider/source field; consult the originating methodology and file-level description. |
| `solaire` | Provider/source field; consult the originating methodology and file-level description. |
| `hydraulique` | Provider/source field; consult the originating methodology and file-level description. |
| `pompage` | Provider/source field; consult the originating methodology and file-level description. |
| `bioenergies` | Provider/source field; consult the originating methodology and file-level description. |
| `ech_physiques` | Provider/source field; consult the originating methodology and file-level description. |
| `hydraulique_step_turbinage` | Provider/source field; consult the originating methodology and file-level description. |

### `acquisition_evidence/manifests/support_source_manifest.csv`

Six support inputs with source URLs, dates, sizes, hashes, and descriptions. Two are staged; four are absent.

Rows: **6** (excluding header). Columns: **6**.

| Column | Definition |
|---|---|
| `file` | Support-source filename. |
| `size_bytes` | Support-source size in bytes. |
| `sha256` | SHA-256 hexadecimal digest. |
| `source_url` | Provider or reference URL. |
| `access_date` | Support-source access date. |
| `description` | Support-source description. |

## Candidate and preliminary-result warnings

- `factor_scenario_vectors_NOT_FROZEN.csv`: B15 and B20 are assumed averages rather than observed zonal mixes; B17 is allocation-sensitive; B10 must be linked to actual charging. Alternative factors are not uncertainty ranges.
- `candidate_10zone_incident_edges_NOT_FROZEN.csv` and `external_boundary_intensity_candidates_NOT_FROZEN.csv`: screening candidates only; no network is scientifically admitted by these tables.
- `preliminary_hourly_comparison.csv`: 32 preliminary rows, not the manuscript's complete 192-baseline/384-row/96-key result archive.
- `PL_pumping_UTC_candidate_*.csv` and `rte_odre_hourly_*.csv`: their derivation scripts were not included, so these tables cannot yet be regenerated from raw evidence using this package alone.

## Revision 3 module

### `revision3/Pregrid_Heat_Pump_Break_Even_Scenarios.csv`

Twenty conditional technology-input rows covering 10 zones and floor/radiator emitters. These are break-even electricity-intensity thresholds, not observed zone-year grid intensities or final rankings. Electricity use and effective COP describe useful-heat conversion; gas and boiler fields are gCO2e/kWh on the stated fuel/useful-heat basis; parity fields are gCO2e/kWh of electricity. The table includes the proposed 84% boiler case, 74% sensitivity, and a flagged-hour-exclusion sensitivity. All rows retain `CONDITIONAL_TECHNOLOGY_INPUT_NOT_GRID_INTENSITY_OR_RANKING` status.

### `revision3/Network_Admission_Diagnostics_Table6.csv`

Six diagnostic rows for DE_LU, PL, and FR in 2022–2023. Fields record source case, common hours, coverage percentage, signed and absolute residual percentages relative to matched load, and admission status. Every row is `admitted=False`; these are QC diagnostics, not validated network solutions.

### `revision3/pregrid_calculation_verification.txt`

Parity-range verification and the expected SHA-256 identities of the upstream When2Heat source and proposed configuration. Source identity matches the public-candidate manifest, but the upstream payloads are not currently staged.

### `revision3/README_Reproduction.md` and scripts

Original Revision 3 reproduction instructions and two programs. See the root `REPRODUCIBILITY.md` for commands and missing-input requirements.

## Master-archive supplement

The 15 files under `master_archive_supplement/` retain their original documentation and schemas. Consult `master_archive_supplement/repository/DATA_DICTIONARY.md`, `SOURCE_REACQUISITION.csv`, and the root `SUPPLEMENTARY_INTEGRATION_REVIEW.md`. A manifest reference does not imply that the referenced payload is included in this draft.

## Revision 6 conditional network module

- `revision6/conditional_network_analysis.py`: conditional proportional-sharing and scenario-analysis implementation. Quantities are MWh and kg; kg/MWh equals g/kWh. Requires the master-archive inputs listed in `revision6/README.md`.
- `revision6/network_protocol.json`: boundary, temporal support, storage, external-factor, technology, and validation protocol. Conditional scenarios do not change observed-network admission.
- `revision6/network_edge_ledger.csv`: 62 reported candidate directed-edge records with native hours and annual MWh; topology is not certified.
- `revision6/network_energy_ledger.csv`: eight area-year/network energy ledgers with coverage, residual, hypothetical supply/withdrawal, and `admitted=False`.
- `revision6/storage_feasibility.csv`: 30 diagnostic storage scenarios with charge/discharge MWh, efficiency, minimum-capacity range, end-stock difference, and `chronology_admitted=False`.
- `revision6/network_signal_scenarios.csv`: 144 hourly-intensity summary scenarios with U/W, production contrast, storage factor, mass residuals, and `admitted=False`.
- `revision6/network_technology_scenarios.csv`: 4,608 technology comparison rows with annual/hourly impacts, relative correction, signs, reversal indicator, analytical bound, and certification.
- `revision6/network_interval_classifications.csv`: 512 conservative annual/hourly/correction enclosures and preference classifications.
- `revision6/network_matched_production_conditional.csv`: 512 matched production/conditional annual and hourly contrasts.
- `revision6/network_robust_classifications.csv`: 192 robust outcomes retaining the loss dimension. The 96 no-loss keys comprise 68 stable-electric and 28 indeterminate.
- `revision6/network_robust_all_losses.csv`: 96 outcomes after pooling loss settings: 62 stable-electric and 34 indeterminate.
- `revision6/verify_revision6_outputs.py` and `table_level_verification.json`: reusable independent table checks and their passing results.
- `artwork/Paper1_R11_Artwork_Verification.csv`: six author-supplied figure-verification records; the corresponding artwork is not staged.

The full Revision 6 source-array run and `network_hourly_enclosures.csv.gz` remain missing. Numerical table checks do not convert candidate or conditional rows into observed-network evidence.
