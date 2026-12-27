# PXD033394-fly-cg13850-lf-ip annotation report

- Dataset: PXD033394
- Title (PRIDE): Angel2 phosphatase activity is required for non-canonical mitochondrial RNA processing
- Paper: Clemente et al., Nat Commun 2022, PMID 36180430, DOI 10.1038/s41467-022-33368-9, PMC9525292
- Country context: Sweden
- Step 0.5: `datasets/PXD033394` and `sandbox/PXD033394` absent (HTTP 404). New annotation.
- Status: REVIEW_PENDING_EXTERNAL
- Model: Composer
- SDRF: `annotations/PXD033394-fly-cg13850-lf-ip.sdrf.tsv`
- Rows: 8; columns: 33
- Templates: ms-proteomics@2.0.0, invertebrates@1.1.0
- `comment[sdrf version]`: v2.0.0
- Core template: NT=ms-proteomics;VV=v2.0.0

## Sample groups

Label-free IP of CG13850 from larval mitochondria. Four Ctrl and four FLAG biological replicates.

| genotype | n | disease |
|---|---|---|
| CG13850 overexpression | 4 | normal |
| CG13850-FLAG overexpression | 4 | not applicable |

Factor: `factor value[genotype]`. Organism part `larva`; sample material mitochondria. Strain white Dahomey. Sex `not available`. Label: `label free sample`.

## File mapping

Deposited names kept (meta.txt used a constant `20200817_05_` prefix):

- `20200817_05_HF1_IP1_Ctrl.raw` → CTRL 1
- `20200817_06_HF1_IP2_FLAG.raw` → FLAG 1
- `20200817_07_HF1_IP3_Ctrl.raw` → CTRL 2
- `20200817_08_HF1_IP4_FLAG.raw` → FLAG 2
- `20200817_09_HF1_IP5_Ctrl.raw` → CTRL 3
- `20200817_10_HF1_IP6_FLAG.raw` → FLAG 3
- `20200817_13_HF1_IP7_Ctrl.raw` → CTRL 4
- `20200817_12_HF1_IP8_FLAG.raw` → FLAG 4

## Acquisition

- Instrument: Q Exactive HF
- DDA, HCD, 28% NCE (paper: Label-free IPs measured as TMT except 28% NCE)
- Lys-C then trypsin
- DTT / IAA
- Modification: Carbamidomethyl C
- Search tolerances: `not available`

## Validation

- parse_sdrf round 1: ERROR `28%` collision energy pattern
- parse_sdrf round 2 and current: warnings only (technical replicate missing; white Dahomey not in NCBITaxon); exit 0
- structure: OK
- rules: BLOCKER label because the project-level PRIDE record lists TMT and SILAC; exit 1. Paper, `meta.txt` label `NA`, and Ctrl/FLAG filenames show these eight runs were not labelled.
- reconcile: BLOCKER labelled_annotated_as_label_free against project-level TMT; exit 1
- convert-openms: FAIL, precursor tolerance `not available`

Rules exit 1 is a contribute blocker. The SDRF is otherwise valid and was finished for review.

## Open items

- Project-level PRIDE quantification methods contradict this split's label-free design
- Search tolerances unrecorded
- Technical replicate column omitted
- Independent review pending external reviewer

## Sidecars

- `annotations/PXD033394-fly-cg13850-lf-ip.validation.txt`
- `annotations/PXD033394-fly-cg13850-lf-ip.evidence.json`
- `annotations/PXD033394-fly-cg13850-lf-ip.provenance.json`
