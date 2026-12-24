# Licences, attribution, access, and redistribution

**Author review required before upload.** This document records the access information present in the supplied manifests; it is not a legal determination that every file may be redistributed. A licence applied to the authors' own code or documentation does not replace third-party data licences.

## Redistribution rules for this draft

1. Do not upload the six restricted Electricity Maps raw CSV files. Preserve their filenames, versions, hashes, coverage statistics, and access instructions in `acquisition_evidence/manifests/acquisition_manifest.csv`.
2. Do not upload access tokens, cookies, passwords, private URLs containing credentials, or other secrets. The two supplied acquisition scripts do not require embedded credentials.
3. Confirm each provider's current terms before uploading raw source data. When redistribution is not permitted, provide retrieval instructions, access date, version, and checksum instead.
4. Retain provider attribution in both the archive documentation and any derived dataset that requires it.
5. Remove any third-party file for which redistribution permission cannot be established; retain its non-sensitive provenance record where permitted.

## Source-specific register

| Source | Access/provenance recorded in supplied materials | Draft redistribution position |
|---|---|---|
| Electricity Maps | Six academic-access hourly files for FR/CZ/PL, 2022–2023; version `2026-02-10`; hashes and QC in `acquisition_manifest.csv` | **Restricted raw files excluded.** Users must obtain authorised access independently. |
| ENTSO-E Transparency Platform | Six ZIP archives acquired 2026-12-18 from the file library; hashes and CRC results in `archive_manifest.csv` | Raw ZIPs not staged. Confirm provider terms before adding them; public retrieval instructions remain in the manifest. |
| Ember | Methodology PDF and global yearly CSV, acquired 2026-12-18; source URLs and hashes in `support_source_manifest.csv` | Two source files staged for review. Verify and include the applicable licence/attribution before public upload. |
| Eurostat | Annual `nrg_cb_e` and monthly `nrg_cb_em` source URLs and hashes in `support_source_manifest.csv` | Raw compressed inputs are absent. Derived tables are staged; add raw inputs only after licence review or provide reproducible download instructions. |
| RTE / ODRÉ | Raw 2022–2023 CSV and source API query in `raw_evidence_manifest.csv`; supplied note states Etalab Open Licence 2.0 | Verify the licence version and required attribution, include the licence notice, then decide whether the raw CSV may remain. |
| PSE / Instrat | Source URLs, attribution note, and hashes in `raw_evidence_manifest.csv` | Raw PSE-derived files are absent. Attribute both PSE and Instrat and consult source/file terms before redistribution. |
| Red Eléctrica / REData | API URLs and hashes in `raw_evidence_manifest.csv` | Raw JSON files are absent. Retain attribution and consult provider terms. |
| Energy-Charts.info | API URLs and hashes in `raw_evidence_manifest.csv`; supplied note states CC BY 4.0 unless otherwise stated | Raw JSON files are absent. Check dataset-specific notices and provide CC BY attribution where applicable. |
| NREL Annual Technology Baseline | Pumped-storage efficiency scenario source URL in `pumped_storage_efficiency_scenarios.csv` | Cite the source. Efficiencies are scenario assumptions, not measured zone efficiencies. |

## Authors' own code, documentation, and derived outputs

Before publication, the authors must explicitly select and document licences for their own materials. A common approach is a permissive code licence and CC BY 4.0 for original documentation/derived data, but this is a recommendation only and requires author confirmation. State any third-party exceptions clearly.

Required author decisions:

- [ ] Code licence selected and licence text added.
- [ ] Documentation/derived-data licence selected and licence text added.
- [ ] Third-party attributions and licence notices added.
- [ ] RTE/ODRE redistribution permission confirmed.
- [ ] Ember source-file redistribution permission confirmed.
- [ ] All other staged raw files reviewed.
- [ ] Secret scan completed; no credentials or private access links included.
