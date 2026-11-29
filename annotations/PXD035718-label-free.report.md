# PXD035718 label-free BALF subset annotation report

Status: validated annotation of the label-free subset; independent review pending.

## Dataset

- Title: *tipSCX-based quantitative proteomic analysis of bronchoalveolar lavage fluids from patients with small cell lung cancers*.
- Publication in PRIDE reference field: Proteomics Clin Appl 2023;17:e2300011 (PMID 36807835).
- PRIDE accession contains 16 deposited files: 14 RAW, `Label_free_txt.rar`, and `TMT_txt.rar`.

## Scope

- This SDRF covers the 10 label-free RAW files:
  - `20210120_{1..5}_T*_BALF.raw` (tumor-bearing lung BALF)
  - `20210120_{1..5}_N_BALF.raw` (non-tumor lung BALF)
- The 4 TMT fraction RAW files (`20210120_TMT-F1.raw` to `20210120_TMT-F4.raw`) are excluded here because no deposited run-to-channel map was available in this session.

## Output

- SDRF: `annotations/PXD035718-label-free.sdrf.tsv`
- Rows x columns: 10 x 22
- Templates: `ms-proteomics` v1.1.0 + `human` v1.1.0

## Evidence and mapping decisions

- Organism, instrument and study context are from the PRIDE project record:
  - organism `Homo sapiens` (NEWT:9606)
  - instrument `Q Exactive` (MS:1001911)
  - BALF from tumor-bearing and non-tumor lungs of SCLC patients
- Sample processing protocol states tryptic digestion and DDA LC-MS/MS analysis on Q Exactive.
- Data processing protocol states MaxQuant v1.6.17.0 against human UniProt with 4.5 ppm main-search tolerance and 1% FDR.
- Source mapping uses the file-name pattern:
  - patient index = `{1..5}`
  - `_T_`/`_T-` = tumor-bearing BALF
  - `_N_` = non-tumor BALF
- `factor value[treatment]` captures the within-patient comparison (tumor-bearing vs non-tumor BALF).

## Validation

- `parse_sdrf validate-sdrf --sdrf_file annotations/PXD035718-label-free.sdrf.tsv --template ms-proteomics --template human --use_ols_cache_only`: pass (no errors).

## Remaining work / limitations

- `TMT_txt.rar` was not unpacked in this session, so the TMT channel-to-sample assignment was not recoverable from deposited evidence.
- The 4 TMT fraction RAW files are therefore not represented in this SDRF yet.
- Patient-level age/sex metadata are not present in the PRIDE project record and are recorded as `not available`.
