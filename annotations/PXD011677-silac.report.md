# PXD011677-silac — SDRF annotation report

**Status:** Review gate PASSED (approved receipt bound to current sha256)

- SDRF: `annotations/PXD011677-silac.sdrf.tsv` — 78 rows × 53 columns; sha256 `f6919b17ea9d7e365ef7c53eb1415d6a6dd2fa3cbe9bf25fee464d47a8f59767`
- Templates: ms-proteomics + human + cell-lines v1.1.0 + clinical-metadata v1.0.0
- Sources: 24 source names; 26 data files
- Evidence manifest: `annotations/PXD011677-silac.evidence.json` (15 claims); validation log: `annotations/PXD011677-silac.validation.txt` (1 round(s))

## Sample groups (factor values → rows)

- control (no doxycycline) | in-gel digestion: 22
- control (no doxycycline) | protein aggregation capture (PAC): 4
- doxycycline, 24 hour + IL-1beta | in-gel digestion: 22
- doxycycline, 24 hour + IL-1beta | protein aggregation capture (PAC): 4
- doxycycline, 24 hour | in-gel digestion: 22
- doxycycline, 24 hour | protein aggregation capture (PAC): 4

## Validation (last round)

- `parse_sdrf validate-sdrf` exit 0
- `sdrf-tools structure` exit 0
- `sdrf-tools check` exit 0
- `sdrf-tools reconcile` exit 0
- `sdrf-tools schema-check` exit 0
- `sdrf-tools manifest-coverage` exit 0

## Independent review
- Verdict: **PASS** (reviewer: fresh-context subagent, `sdrf-adversarial-review`), artifact sha256 `f6919b17ea9d7e365ef7c53eb1415d6a6dd2fa3cbe9bf25fee464d47a8f59767`
- Remaining findings:
  - [minor] source name, all 78 rows (in-gel replicate n vs PAC replicate n): manuscript.txt Methods: 'mixed to produce 4 separate samples ... Elution from GFP-Trap beads were evenly split into half for either in-gel or PAC analysis'. Correction criterion: if pairing becomes available (e.g. author confirmation that MaxQuant Ingel_n and PACn are the same mix), share source nam
  - [minor] characteristics[ancestry category], rows 1-78: CVCL_0042.txt: 'CC   Population: Caucasian.' and genome ancestry ~92% European. Could be 'European' (HANCESTRO) if the repository convention allows Cellosaurus-derived ancestry.
  - [minor] characteristics[cell type], rows 1-78; characteristics[organism part], rows 1-78: manuscript.txt Methods cell culture paragraph; CVCL_0042.txt 'Derived from site: In situ; Bone, tibia'. Optional refinement; not required for validation.
  - [minor] characteristics[treatment] / factor value[treatment], rows 1-78: parse_sdrf warnings for 'control (no doxycycline)', 'doxycycline, 24 hour', 'doxycycline, 24 hour + IL-1beta'; clinical-metadata 1.0.0 documentation. Warning-level only.

## Values left as `not available`

- characteristics[ancestry category]
- characteristics[cell type]

## Open items / limitations

- sdrf-tools reconcile may report organism or instrument mismatches because PRIDE lists two organisms and two instruments for the whole project; each file holds one organism, and the instrument is set per RAW from RAW headers / file names (LUMOS1 = Orbitrap Fusion Lumos; QE3/QE5 = Q Exactive HF-X).
- Europe PMC REST returned HTTP 500 for this article; the full text was taken from NCBI PMC efetch (PMC6495262) and supplementary files from the Europe PMC supplementaryFiles endpoint.
- The deposit was split into four SDRFs (PXD011677 = HeLa, PXD011677-raw264 = RAW 264.7, PXD011677-muscle = mouse tissue, PXD011677-silac = U2OS SILAC AP-MS) because human/vertebrate templates and tissue/cell-line material cannot share one file. Together they cover all 163 deposited RAW files (101 digestion, 8 phospho, 22 secretome/base proteome, 6 tissue, 26 AP-MS).
- Doxycycline concentration and IL-1beta dose and duration are not stated.
- sdrf-tools check may flag correct SILAC UNIMOD names (Label:13C(6)15N(2) etc.); verified in OLS/UNIMOD.
