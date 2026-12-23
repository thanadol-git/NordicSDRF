# PXD062859-proteome — SDRF annotation report

**Status:** Review gate PASSED (approved receipt bound to current sha256)

- SDRF: `annotations/PXD062859-proteome.sdrf.tsv` — 60 rows × 48 columns; sha256 `c1aaf5c2c088f209f3ad59067af5b7c55c4209af318c8d286531367de72a951a`
- Templates: cell-lines v1.1.0 + clinical-metadata v1.0.0 + human v1.1.0 + ms-proteomics v1.1.0
- Sources: 60 source names; 60 data files
- Evidence manifest: `annotations/PXD062859-proteome.evidence.json` (23 claims); validation log: `annotations/PXD062859-proteome.validation.txt` (1 round(s))

## Sample groups (factor values → rows)

- 40 minute | FGFR2 knockout | fibroblast growth factor 1: 3
- 40 minute | FGFR2 knockout | fibroblast growth factor 10: 3
- 40 minute | FGFR2 knockout | fibroblast growth factor 3: 3
- 40 minute | FGFR2 knockout | fibroblast growth factor 7: 3
- 40 minute | FGFR2 knockout | untreated: 3
- 40 minute | wild type | fibroblast growth factor 1: 3
- 40 minute | wild type | fibroblast growth factor 10: 3
- 40 minute | wild type | fibroblast growth factor 3: 3
- 40 minute | wild type | fibroblast growth factor 7: 3
- 40 minute | wild type | untreated: 3
- 72 hour | FGFR2 knockout | fibroblast growth factor 1: 3
- 72 hour | FGFR2 knockout | fibroblast growth factor 10: 3
- 72 hour | FGFR2 knockout | fibroblast growth factor 3: 3
- 72 hour | FGFR2 knockout | fibroblast growth factor 7: 3
- 72 hour | FGFR2 knockout | untreated: 3
- 72 hour | wild type | fibroblast growth factor 1: 3
- 72 hour | wild type | fibroblast growth factor 10: 3
- 72 hour | wild type | fibroblast growth factor 3: 3
- 72 hour | wild type | fibroblast growth factor 7: 3
- 72 hour | wild type | untreated: 3

## Validation (last round)

- `parse_sdrf validate-sdrf` exit 0
- `sdrf-tools structure` exit 0
- `sdrf-tools check` exit 0
- `sdrf-tools reconcile` exit 0
- `sdrf-tools schema-check` exit 0
- `sdrf-tools manifest-coverage` exit 0

## Independent review
- Verdict: **PASS** (reviewer: fresh-context subagent, `sdrf-adversarial-review`), artifact sha256 `c1aaf5c2c088f209f3ad59067af5b7c55c4209af318c8d286531367de72a951a`
- Remaining findings:
  - [minor] characteristics[treatment] rows with F1/F3/F10: Manifest limitation acknowledges inference; tag pattern consistent with FGFR2b ligands.
  - [minor] characteristics[culture medium] / treatment: Paper: 'T47D were serum starved overnight and treated with 100 ng/mL of FGF7'. Optional; could be noted in a comment or culture medium value.
  - [minor] file: sdrf-tools score completeness note; values not required.

## Values left as `not available`

- characteristics[dose]

## Open items / limitations

- Split by the reviewer's request: PXD062859-phospho.sdrf.tsv (120 STY runs) and PXD062859-proteome.sdrf.tsv (60 PRO runs) share source names because both come from one peptide sample per replicate; pairing by replicate index is an inference.
- F1/F3/F10 = FGF1/FGF3/FGF10 is inferred from tags; the paper describes only FGF7 (100 ng/mL). Dose of the other ligands is not stated (not available).
- Paper text says Q Exactive HF and gives resolution/fill times swapped vs the RAW method names; RAW headers (Orbitrap Exploris 480) are used. Collision energy 28 NCE is from the paper text only.
- Cellosaurus was unreachable during this session; age/sex/disease/sampling site from BTO:0001248. Passage number not stated.
- Known tool false positives: reconcile reports instrument mismatch (PRIDE says Q Exactive HF, RAW says Exploris 480).
- Proteome runs were all acquired 20211712 (as named), one batch.
