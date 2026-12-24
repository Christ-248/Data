# Draft Zenodo metadata

**Do not publish until all bracketed author/DOI/licence fields are resolved.** The title and description below deliberately describe the current supporting-evidence scope. If the complete computational workflow is added, use the alternative full-replication title and remove the incompleteness warning only after a clean reproduction passes.

## Recommended current title

Acquisition and supporting evidence for: Temporal resolution and technology-ranking stability in operational electricity carbon accounting: Evidence from three European electricity systems

## Alternative title after full completion

Replication package for: Temporal resolution and technology-ranking stability in operational electricity carbon accounting: Evidence from three European electricity systems

## Metadata fields

| Field | Draft value / required action |
|---|---|
| Upload type | Dataset |
| Version | `0.1.0-draft` for this incomplete staging package; use a release version only after final QC |
| Publication date | Set to the actual Zenodo publication date |
| Creators | [AUTHOR NAMES REQUIRED; match manuscript order and spelling] |
| Affiliation | School of Energy and Environmental Engineering, University of Science and Technology Beijing, Beijing 100083, China — confirm for each applicable author |
| ORCID | [ADD EACH AVAILABLE AUTHOR ORCID] |
| Contact | [CORRESPONDING AUTHOR EMAIL REQUIRED] |
| Access right | Open access for redistribution-permitted materials; restricted source data remain external |
| Licence | [AUTHOR DECISION REQUIRED; distinguish original code/docs/data from third-party exceptions] |
| Manuscript relation | [ADD MANUSCRIPT DOI OR SUBMISSION IDENTIFIER WHEN AVAILABLE] |
| Supplementary material | [ADD RELATED DOI/URL IF DEPOSITED SEPARATELY] |
| Funding | No specific funding declared in the supplied manuscript; authors must reconfirm |
| Keywords | Life cycle inventory; temporal resolution; electricity carbon intensity; technology-ranking stability; heat pumps; electric vehicles; dynamic LCA; reproducibility |

## Draft description

This dataset documents acquisition and supporting evidence for a study comparing annual, system-demand-weighted annual, and hourly operational electricity carbon accounting in France, Czechia, and Poland for 2022–2023. It contains source and acquisition manifests, SHA-256 integrity records, ENTSO-E acquisition quality-control tables, RTE/ODRE and Ember supporting material, Eurostat-derived balance and pumped-storage tables, observed node/edge inventories, explicitly labelled candidate inputs, and preliminary hourly comparisons.

The six Electricity Maps raw files were obtained through authorised academic access and are not redistributed. Their filenames, versions, sizes, temporal-coverage statistics, estimated-hour counts, and SHA-256 hashes are provided so authorised users can verify independently obtained copies. Other raw sources are included only where supplied for this draft; redistribution rights must be confirmed before publication. Consult `LICENSES_AND_ACCESS.md`.

**Scope warning:** version `0.1.0-draft` is an acquisition/supporting-evidence package, not a complete computational replication of the manuscript. Files labelled `NOT_FROZEN` or `candidate` are not approved final inputs. The complete analysis code, frozen configurations, scenario ledgers, derived technology-load inputs, final results, and verification gates remain to be added. See `REPRODUCIBILITY.md` and `UPLOAD_CHECKLIST.md`.

## Recommended Zenodo communities/categories

Select only communities and subject categories that genuinely match the submission, such as environmental science, life cycle assessment, energy systems, or reproducible research. Do not claim journal endorsement or community acceptance before it is granted.

## Citation text template

[AUTHORS] ([YEAR]). *Acquisition and supporting evidence for: Temporal resolution and technology-ranking stability in operational electricity carbon accounting: Evidence from three European electricity systems* (Version [VERSION]) [Data set]. Zenodo. https://doi.org/[DOI]
