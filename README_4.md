# Acquisition and supporting evidence — DRAFT Zenodo package

## Associated manuscript

**Temporal resolution and technology-ranking stability in operational electricity carbon accounting: Evidence from three European electricity systems**

## Package status

**DRAFT — acquisition/supporting-evidence module only; not yet a complete computational replication package.**

This draft organizes the 34 supplied source, manifest, quality-control, candidate, and preliminary-result files and adds the documentation needed for review. It does not contain the complete model code, final scenario/configuration ledgers, derived heat-pump/COP/EV input series, complete manuscript outputs, or final verification-gate results. Those omissions must be resolved before the archive is described as fully reproducing the manuscript.

## Study scope

The manuscript examines annual, system-demand-weighted annual, and hourly operational electricity carbon accounting for six area-years in France, Czechia, and Poland (2022–2023). The acquisition material includes Electricity Maps provenance, ENTSO-E generation/load/physical-flow audits, RTE/ODRE, Ember, Eurostat, pumped-storage references, observed node/edge inventories, and candidate model inputs.

## Start here

1. Read `LICENSES_AND_ACCESS.md` before redistributing any third-party file.
2. Read `REPRODUCIBILITY.md` to distinguish the currently executable acquisition audits from the incomplete scientific workflow.
3. Consult `DATA_DICTIONARY.md` for file-level provenance, table schemas, units, and candidate-data warnings.
4. Run `python verify_integrity.py` from this directory to verify the staged files against `SHA256SUMS.txt`.
5. Read `SUPPLEMENTARY_INTEGRATION_REVIEW.md` for the later master-archive documentation and its scientific-version conflict.
6. Complete `UPLOAD_CHECKLIST.md` and replace all author, DOI, licence, and version placeholders before publication.

## Supplementary master-archive documentation

Fifteen later supplementary files are preserved under `master_archive_supplement/` in their original `pilot_2year/qc/` and `repository/` layout. They add a 90-entry public-candidate manifest, source-reacquisition register, Round 3 runbook, scientific-status report, lossless-compression map, and archive-building/restoration scripts. Most referenced payloads are not included, so these programs cannot rebuild the master archive from this package alone.

**Critical consistency warning:** the supplementary scientific-status record reports zero admitted network-years and no empirical results, whereas the current manuscript reports numerical findings. This is a submission-blocking version-consistency issue requiring author reconciliation; see `SUPPLEMENTARY_INTEGRATION_REVIEW.md`.

Six Revision 3 files are preserved under `revision3/`. They contain conditional heat-pump parity calculations, six network-admission diagnostic rows, two reproduction scripts, and a runbook. Formula and source-hash checks pass, but the upstream When2Heat/configuration and diagnostic ledgers are not present here, so the scripts cannot yet be rerun from this package alone.

The `revision6/` module adds the conditional network-analysis program, protocol, and output ledgers. Independent table-level checks pass, including exact reproduction of the 96-key robust classifications. Full source execution remains blocked by missing master-archive inputs; see `revision6/README.md`. The `artwork/` directory preserves the R11 figure-verification ledger, but not the artwork itself.

## Directory layout

```text
acquisition_evidence/
  scripts/                 Supplied acquisition and support-table scripts
  raw/                     Expected ENTSO-E ZIP files; raw archives not staged
  support/                 Support inputs and their README
  manifests/               Electricity Maps and raw/support provenance
  qc/                      Acquisition audit outputs and derived support tables
  raw_evidence/            Supplied raw evidence (currently RTE/ODRE only)
  candidates/              Explicitly unfrozen research candidates
  derived_hourly/          Candidate/raw-aligned hourly tables
  reference/               Pumped-storage and voltage-boundary references
results_preliminary/       Preliminary comparisons, not complete final results
computational_reproduction/ Required final model workflow; currently incomplete
supplementary/             Required final supplementary material; currently incomplete
master_archive_supplement/ Preserved later repository/runbook documentation
revision3/                 Conditional pre-grid calculations and QC diagnostics
revision6/                 Conditional network code, protocol, ledgers, and checks
artwork/                   R11 artwork-verification metadata; figures not staged
```

## What is established

- Six Electricity Maps files are identified by filename, version, size, SHA-256, temporal coverage, and estimated-hour statistics. The restricted raw files are not included.
- Six ENTSO-E archives and 72 monthly members are documented. Archive CRC results and detailed monthly QC tables are supplied, but the ZIP files themselves are not staged.
- The supplied RTE and Ember raw/support files match the hashes recorded in their manifests.
- Two Python scripts document the ENTSO-E acquisition audit and construction of Eurostat/Ember/EIC support tables.

## What must not be misinterpreted

- Files labelled `NOT_FROZEN`, `candidate`, or rows labelled `CANDIDATE` are not final approved scientific inputs.
- `results_preliminary/preliminary_hourly_comparison.csv` contains 32 preliminary comparison rows; it is not the complete set of manuscript results.
- Observed node/edge tables describe source topology and do not constitute scientific admission of a network boundary.
- Static GWP100 hourly accounting in the manuscript is not equivalent to a time-dependent climate-impact model or a consequential/marginal-emissions analysis.
- Absence of a raw file from this draft does not imply that it is unnecessary. See `source_file_presence_audit.csv` and the access notes.

## Integrity and provenance

- `archive_file_register.csv` records every staged file, size, SHA-256, category, and table schema where applicable.
- `SHA256SUMS.txt` supports independent integrity verification.
- `source_file_presence_audit.csv` reconciles all files referenced by the four acquisition/support manifests against this staged package.
- Original source paths inside provenance manifests are retained as historical identifiers; they are not promises that those paths exist in this archive.

## Final-completion requirement

Do not publish this draft as the manuscript's full replication archive until the core workflow and final outputs have been added and a clean-directory reproduction has passed. A supporting-evidence-only deposit is possible if its title, description, and manuscript Data Availability statement accurately disclose that limited scope.
