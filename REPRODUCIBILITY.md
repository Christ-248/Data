# Reproducibility guide

## Current status

This draft supports **integrity checking and partial acquisition-audit reproduction**. It does not yet support end-to-end reproduction of the manuscript's scientific results.

The supplied scripts explicitly perform acquisition QC and support-table construction. They do not freeze scientific network boundaries, approve candidate factors, construct all model inputs, run the technology comparisons, or generate final validation gates.

## Software

- Python 3 is required for the two supplied scripts.
- Python dependencies: `pandas` and `numpy`.
- `requirements-acquisition.txt` lists dependencies but is not a complete lockfile. Before final publication, record the exact Python and package versions used for the accepted run.
- No API token is embedded or required by the two supplied scripts; they operate on locally acquired source files.

## 1. Verify staged-file integrity

From the package root:

```bash
python verify_integrity.py
```

A successful run prints the number of verified files and `PASS`. A missing or modified file is reported as a failure.

## 2. Create an acquisition environment

Example using Python virtual environments:

```bash
python -m venv .venv
```

Activate the environment using the command appropriate to the operating system, then run:

```bash
python -m pip install -r requirements-acquisition.txt
```

Record exact versions after the final successful run, for example with `python --version` and `python -m pip freeze`, and add the resulting lock information to the final archive.

## 3. Reproduce the ENTSO-E acquisition audit

Place the six ENTSO-E ZIP archives identified in `acquisition_evidence/qc/archive_manifest.csv` into:

```text
acquisition_evidence/raw/
```

Then run from the package root:

```bash
python acquisition_evidence/scripts/audit_acquisition.py
```

The script reads `acquisition_evidence/raw/*.zip` and writes to `acquisition_evidence/qc/`. Its expected successful terminal message is:

```text
PASS: 72 unique monthly source members, all six archives CRC checked.
```

The script verifies archive CRCs, monthly-member completeness, timestamps, supported resolutions, primary-field blanks, and observed node/edge inventories. These are acquisition checks, not scientific-admission decisions.

## 4. Rebuild the support tables

`build_support_tables.py` expects these six source files in `acquisition_evidence/support/`:

- `Ember_electricity_data_methodology.pdf` — methodology companion, not read by the script.
- `Ember_yearly_electricity_global.csv` — supplied.
- `Eurostat_nrg_cb_e.tsv.gz` — not supplied.
- `Eurostat_nrg_cb_em_2021-2023.tsv.gz` — not supplied.
- `entsoe_eic_registry_20261218.json` — not supplied.
- `eurostat_balance_code_visible_excerpt.json` — not supplied.

After the required inputs have been lawfully obtained and placed in that directory, run:

```bash
python acquisition_evidence/scripts/build_support_tables.py
```

The script also reads acquisition outputs from `acquisition_evidence/qc/`; run the acquisition audit first. It constructs Eurostat long tables, pumped-storage reconciliation references, Ember subsets/candidates, EIC reconciliation, and external-boundary screening candidates. It does not produce final model intensities or scientific gate decisions.

## 5. Supplementary master-archive runbook

A later set of repository documents is preserved under `master_archive_supplement/repository/`. Its `RUNBOOK.md` describes cached Round 1–3 routines and pinned package versions; its `SOURCE_REACQUISITION.csv` documents source URLs and hashes. The associated public manifest lists 90 payload entries, but most payloads were not supplied in this transfer. Therefore the master builder, XZ restoration script, Round 1–3 commands, and validation-gate workflow cannot be executed from this package alone. See `SUPPLEMENTARY_INTEGRATION_REVIEW.md`.

The supplementary scientific-status record also conflicts with the manuscript's empirical-results state. Do not select or execute a supposedly final workflow until the authors identify the authoritative analysis version and supply its payloads.

### Revision 3 conditional calculations

The `revision3/` module provides two scripts and reference outputs. After the missing upstream master-archive inputs are restored, the documented commands are:

```bash
python revision3/calculate_pregrid_break_even.py . hp_reproduced.csv
python revision3/build_diagnostic_table.py . qc_reproduced.csv
```

The first script requires `repair_round3/outputs/When2Heat_candidate_2022_and_2023_paired_scenarios.csv.gz` and `repair_round3/config/proposed_input_freeze_v0.3.json`. The second requires diagnostic ledgers under `repair_round1/outputs`, `repair_round2/outputs`, and `repair_round3/outputs`. Those payloads are not currently staged, so these commands are documented but have not been executed here.

Independent table-level checks passed for all 20 heat-pump rows: effective-COP, boiler-emissions, 84%/74% parity formulas, verification min/max values, and source/config hash identities. All six diagnostic rows have coverage values consistent with `common_hours/8760 × 100` and `admitted=False`. These checks do not replace execution against the upstream source arrays.

### Revision 6 conditional network module

The supplied `revision6/conditional_network_analysis.py` is the central conditional flow-attribution implementation. Its protocol expressly preserves `admitted=False` and uses hypothetical balance-closing flows and annual-support storage bookkeeping. The intended full command is `python revision6/conditional_network_analysis.py .` from an assembled master root. The complete dependency list is in `revision6/README.md`.

This full source-array analysis has not been executed here: Revision 4, validation-gate NPZ/native series, EV/weather/loss payloads, and the expected master-root layout are missing. The generated `network_hourly_enclosures.csv.gz` was also not supplied.

An independent table-level verifier is included and has passed:

```bash
python revision6/verify_revision6_outputs.py
```

It verifies annual residual and coverage equations, storage identities, technology reversal logic, interval classifications, and robust aggregations. Results are recorded in `revision6/table_level_verification.json`. This is meaningful numerical QC, but not a substitute for full source regeneration.

## 6. Scientific reproduction — currently blocked

The following must be added under `computational_reproduction/` before full reproduction is claimed:

- model entry point and all imported analysis modules;
- exact environment/lockfile and execution instructions;
- frozen network, factor, boundary, weather, technology, and scenario configurations;
- scenario ledgers defining the 192 baseline comparisons and all sensitivity variants;
- final heat-demand, COP, heat-pump, boiler, EV-charging, loss, and comparator inputs;
- code used to derive the RTE and PL hourly candidate tables;
- chronological storage/pumped-storage treatment and reconciliation checks;
- complete baseline, sensitivity, parity-distance, certification, and validation-gate outputs;
- figure/table regeneration scripts and final Supplementary S1–S5;
- expected checksums and tolerances for accepted outputs.

## 7. Required clean-directory test

After the missing workflow is added:

1. Extract the archive into a new directory with no access to the authors' original project folders.
2. Install only the documented environment.
3. Obtain restricted/public raw inputs using the access instructions; do not rely on hidden local files.
4. Verify all source hashes and coverage checks.
5. Run the documented workflow from a single entry point.
6. Regenerate every manuscript table and figure.
7. Compare final outputs using stated numerical tolerances, not visual inspection alone.
8. Confirm the expected baseline/scenario row counts and validation gates without treating row count alone as scientific validation.
9. Record the test date, software versions, runtime, hardware, and any unavoidable deviations.

## Reproducibility limitations that must remain disclosed

- Electricity Maps is an external model/provider series, not independent measured ground truth.
- Provider revisions can change downloaded data even when query parameters are unchanged; versions and hashes therefore matter.
- Current EIC registry snapshots do not prove retrospective 2022–2023 topology.
- Candidate factor alternatives are not uncertainty distributions or harmonized process inventories.
- Acquisition QC cannot establish physically admitted consumption attribution.
