# Supplementary master-archive integration review

## Material received

Fifteen supplementary files were supplied from the `Zenodo_Public_Candidate` master-archive structure. They are preserved under `master_archive_supplement/` using their original relative layout:

- `pilot_2year/qc/audit_acquisition.py`
- `pilot_2year/qc/build_support_tables.py`
- thirteen files under `repository/`

The two acquisition scripts are byte-identical to the scripts already stored under `acquisition_evidence/scripts/`. They are retained in the supplement to preserve the original master-archive structure.

## Validation completed

- The public candidate file manifest contains **90 payload entries**.
- The companion SHA-256 file contains the same **90 paths**, with no manifest/checksum mismatches.
- Thirteen attached files that are listed as payload entries match their recorded SHA-256 hashes.
- The two acquisition scripts match the previously supplied copies exactly.
- `Zenodo_Public_Candidate_FILE_MANIFEST.csv` and `Zenodo_Public_Candidate_SHA256SUMS.txt` are generated archive-integrity documents rather than payload entries, so their absence from the 90-entry payload list is expected.
- All four attached Python files pass syntax compilation.
- `ZENODO_METADATA_DRAFT.json` parses as valid JSON.

These checks establish internal consistency of the supplied documentation, not the presence or scientific validity of the full 90-file public payload.

## Important limitation: manifest entries are not attached payloads

The file manifest references source CSV/XZ files, analysis and validation scripts, candidate profiles, Eurostat evidence, and other research outputs. Most of those payloads were not included in this supplementary transfer. Consequently:

- `build_master_archive.py` cannot rebuild the master archive from this package alone.
- `restore_large_csvs.py` cannot restore the two large CSVs because their `.csv.xz` payloads are absent here.
- The Round 1–3 and validation-gate commands in `RUNBOOK.md` require the original extracted master archive and its public/private directory structure.
- Statements in `SCIENTIFIC_STATUS.md` about recovered files, tests, and diagnostics remain author-supplied status claims until the corresponding payloads and verification outputs are available for inspection.

## Submission-blocking scientific-version conflict

`master_archive_supplement/repository/START_HERE.md` and `SCIENTIFIC_STATUS.md` describe a diagnostic checkpoint with:

- zero admitted network-years;
- zero empirical electricity carbon-intensity or technology preference-reversal results;
- scientific gates G0–G2 open or blocked;
- empirical atlas work not started.

The current manuscript and `results_preliminary/preliminary_hourly_comparison.csv`, by contrast, contain numerical empirical comparisons and technology-ranking results. These versions cannot both describe the same frozen study state without explanation.

Before submission or Zenodo publication, the authors must:

1. Identify the chronological relationship between the diagnostic checkpoint and the manuscript analysis.
2. Define which code, data freeze, and gate protocol produced the manuscript's reported results.
3. Reconcile the meaning of “admitted” network-years with the manuscript's conditional/production model branches.
4. Either update the scientific-status record to document the later accepted analysis transparently, or revise/remove manuscript results that have not passed the required gates.
5. Provide the actual analysis code, final configuration, result tables, and verification evidence supporting the selected version.

No numerical result has been deleted or changed during this integration. The conflict is preserved explicitly for author resolution.

## Metadata and documentation relationship

The root documentation describes the manuscript-specific acquisition/evidence package. The supplementary `repository/` documents describe the broader private master archive and its proposed public candidate. Their titles, version labels, and scientific-status statements are not silently merged. Final Zenodo metadata must use one consistent study version and accurately distinguish diagnostic checkpoints from final empirical outputs.

## Current integration decision

The supplementary material improves provenance, source-reacquisition documentation, compression handling, and diagnostic-runbook coverage. It does **not** complete the manuscript's computational replication package or final Supplementary S1–S5. The package remains a draft and the scientific-version conflict is now a required submission check.

## Revision 3 diagnostic module received

Six additional files are preserved under `revision3/`: a reproduction README, two Python scripts, the 20-row conditional heat-pump parity table, the six-row network-admission diagnostic table, and a calculation-verification record.

Checks completed:

- Both Python scripts pass syntax compilation.
- The heat-pump table contains 10 zones × two emitter classes.
- Effective-COP, boiler-emissions, 84% boiler parity, and 74% sensitivity formulas are numerically consistent for all 20 rows.
- The independently recalculated parity ranges match `pregrid_calculation_verification.txt`: floor 779.570930–1008.242753 and radiator 644.140146–969.459287 gCO2e/kWh.
- The recorded When2Heat source and proposed-configuration SHA-256 values match entries in the 90-entry public-candidate manifest.
- All six diagnostic rows have `admitted=False`; their coverage percentages match `common_hours/8760 × 100`.

Execution remains blocked because the upstream When2Heat CSV.GZ, proposed configuration JSON, and DE/PL/FR diagnostic ledgers are referenced but not included in this transfer. The README also refers to a Revision 3 `SHA256SUMS.txt`, which was not among the six attachments; the package-level checksum register covers the six supplied files instead.

These files strengthen diagnostic and conditional-calculation documentation. They do not constitute actual zone-year grid intensities, final technology rankings, network admission, or resolution of the scientific-version conflict.

## Revision 6 conditional analysis and R11 artwork received

Eleven Revision 6 network files and one R11 artwork-verification file were supplied. The Revision 6 module materially improves the computational archive because it includes the central conditional-analysis implementation, protocol, and result ledgers.

Independent table-level verification passed for:

- eight energy-ledger residual/coverage identities;
- 30 storage efficiency/end-stock identities;
- 4,608 technology-scenario reversal and relative-percent identities;
- 512 interval-classification rows;
- exact regeneration of the 192-row loss-specific robust ledger;
- exact regeneration of the 96-key loss-pooled robust ledger.

The no-loss subset contains **68 stable-electric and 28 indeterminate keys**, matching the current manuscript's reported robust split. Pooling both loss settings gives **62 stable-electric and 34 indeterminate**. No robust key is stable-fuel and no certified technology row reverses.

The primary mixed/proxy/mid/no-loss technology subset contains 128 rows, zero strict reversals, and 126 certified rows. The complete stress ledger contains 4,608 rows, 52 strict reversals, and 4,077 certified rows. These are scenario-specific counts and must not be substituted for separately defined manuscript baseline counts.

The new protocol helps clarify the version conflict: conditional empirical outputs exist, while observed-network admission remains false. The earlier statement “zero empirical results” is therefore too broad if it is intended to describe this Revision 6 branch. The authors should narrow it to “zero physically admitted network-years/results” or document a different chronology. The numerical ledgers support conditional results, not measured-network validation.

Full source execution remains blocked by missing Revision 4, validation-gate native/NPZ arrays, EV/weather/loss inputs, `accounting_core.py`, and the expected master-root layout. The script's hourly enclosure gzip is also absent. A reusable verifier and detailed dependency README are included under `revision6/`.

The R11 CSV lists six artwork verification records, but the PDF/TIFF figures were not supplied. Artwork compliance remains author-reported rather than independently verified.
