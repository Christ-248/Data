# Zenodo completion and upload checklist

## A. Documentation prepared in this draft

- [x] Archive README and scope warning.
- [x] File-level and column-level data dictionary.
- [x] Source access and redistribution register.
- [x] Partial acquisition reproduction instructions.
- [x] Draft Zenodo metadata and citation template.
- [x] Draft Data Availability statement options.
- [x] Staged-file SHA-256 manifest and verification script.
- [x] Source-manifest presence/integrity audit.

## B. Scientific inputs and final decisions still required

- [ ] Reconcile the supplementary record of zero admitted network-years/no empirical results with the manuscript's numerical findings; document the authoritative data/code freeze and gate history.
- [ ] Replace all `NOT_FROZEN` research candidates with approved, versioned final inputs or move them to a clearly excluded exploratory supplement.
- [ ] Freeze and justify network boundaries and aliases for each area-year.
- [ ] Resolve assumed B15/B20 factors and allocation-sensitive B17 treatment; document sensitivity interpretation.
- [ ] Approve pumped-storage efficiency scenarios and chronological storage treatment.
- [ ] Supply scripts that derive RTE and PL hourly tables from raw evidence.
- [ ] Supply final heat/COP/EV/charging/loss/comparator input series and their provenance.
- [ ] Record final scenario ledgers and all configuration files.

## C. Code and outputs still required

- [ ] Add complete analysis source code and one documented entry point.
- [ ] Add the upstream Revision 3 When2Heat/configuration and DE/PL/FR diagnostic ledgers, then rerun both supplied Revision 3 scripts and compare outputs exactly.
- [ ] Assemble Revision 4, validation-gate, native NPZ, EV/weather/loss, and master-root inputs; run `revision6/conditional_network_analysis.py` and regenerate all supplied ledgers plus the missing hourly enclosure gzip.
- [ ] Add final PDF/TIFF artwork and generation scripts; independently verify the six R11 artwork records.
- [ ] Add exact Python/environment lock information.
- [ ] Add all baseline and sensitivity outputs underlying the manuscript.
- [ ] Add certification and persistence outputs for every reported comparison key.
- [ ] Add final validation-gate outputs and numerical reconciliation checks.
- [ ] Add figure/table generation code and final publication-resolution figures.
- [ ] Add final Supplementary S1–S5.
- [ ] Confirm that preliminary outputs are either replaced by final outputs or explicitly labelled as non-final.

## D. Access, licensing, and metadata

- [ ] Confirm redistribution permission for every included third-party file.
- [ ] Keep restricted Electricity Maps raw files out of the public archive.
- [ ] Confirm RTE/ODRE licence and attribution text before including its raw CSV.
- [ ] Add licences for original code, documentation, and derived data.
- [ ] Add author names, ORCIDs, affiliations, contact details, and correct manuscript relation.
- [ ] Replace DOI/version placeholders only with real assigned values.
- [ ] Scan the complete archive for tokens, passwords, cookies, private paths containing sensitive information, and unintended personal data.

## E. Final clean-room acceptance

- [ ] Extract the upload candidate into a new clean directory.
- [ ] Verify every staged-file checksum.
- [ ] Reacquire or independently obtain omitted raw inputs using the documented instructions.
- [ ] Verify raw-source hashes, versions, temporal coverage, and missingness.
- [ ] Run the complete workflow without access to original local project directories.
- [ ] Regenerate all final tables and figures within stated tolerances.
- [ ] Confirm expected scenario/comparison counts and all scientific validation gates.
- [ ] Record clean-room test date, environment, runtime, hardware, and deviations.
- [ ] Review the exact ZIP after upload to Zenodo, then publish and insert the real DOI/URL into the manuscript.

## Current release recommendation

**Do not publish this as a full replication package.** A supporting-evidence release may proceed only after the licensing review and metadata completion, with the limited scope stated prominently in both Zenodo and the manuscript.
