# PXD062859-phospho — SDRF annotation report

**Status:** Review gate PASSED (approved receipt bound to current sha256)

- SDRF: `annotations/PXD062859-phospho.sdrf.tsv` — 120 rows × 50 columns; sha256 `8fa564f7b9ed7401a550a70d19b9c6d167ae412a2c6e3606e73103171f89b022`
- Templates: cell-lines v1.1.0 + clinical-metadata v1.0.0 + human v1.1.0 + ms-proteomics v1.1.0
- Sources: 60 source names; 120 data files
- Evidence manifest: `annotations/PXD062859-phospho.evidence.json` (23 claims); validation log: `annotations/PXD062859-phospho.validation.txt` (1 round(s))

## Sample groups (factor values → rows)

- 40 minute | FGFR2 knockout | fibroblast growth factor 1: 6
- 40 minute | FGFR2 knockout | fibroblast growth factor 10: 6
- 40 minute | FGFR2 knockout | fibroblast growth factor 3: 6
- 40 minute | FGFR2 knockout | fibroblast growth factor 7: 6
- 40 minute | FGFR2 knockout | untreated: 6
- 40 minute | wild type | fibroblast growth factor 1: 6
- 40 minute | wild type | fibroblast growth factor 10: 6
- 40 minute | wild type | fibroblast growth factor 3: 6
- 40 minute | wild type | fibroblast growth factor 7: 6
- 40 minute | wild type | untreated: 6
- 72 hour | FGFR2 knockout | fibroblast growth factor 1: 6
- 72 hour | FGFR2 knockout | fibroblast growth factor 10: 6
- 72 hour | FGFR2 knockout | fibroblast growth factor 3: 6
- 72 hour | FGFR2 knockout | fibroblast growth factor 7: 6
- 72 hour | FGFR2 knockout | untreated: 6
- 72 hour | wild type | fibroblast growth factor 1: 6
- 72 hour | wild type | fibroblast growth factor 10: 6
- 72 hour | wild type | fibroblast growth factor 3: 6
- 72 hour | wild type | fibroblast growth factor 7: 6
- 72 hour | wild type | untreated: 6

## Validation (last round)

- `parse_sdrf validate-sdrf` exit 0
- `sdrf-tools structure` exit 0
- `sdrf-tools check` exit 1
- `sdrf-tools reconcile` exit 0
- `sdrf-tools schema-check` exit 0
- `sdrf-tools manifest-coverage` exit 0

## Independent review
- Verdict: **PASS** (reviewer: fresh-context subagent, `sdrf-adversarial-review`), artifact sha256 `8fa564f7b9ed7401a550a70d19b9c6d167ae412a2c6e3606e73103171f89b022`
- Remaining findings:
  - [minor] characteristics[cell line] rows 1-120: Validator warning: 'T47D' not found in clo;bto;efo. Other repo SDRFs use Cellosaurus names (MCF-7, HCT 116).
  - [minor] characteristics[treatment] / factor value[treatment] rows with F1/F3/F10: manuscript.txt mentions only FGF7 (F7); RAW and MaxQuant tags F1/F3/F10.
  - [minor] characteristics[disease] rows 1-120: BTO:0001248: 'Tumor: carcinoma, ductal'; PRIDE disease 'Breast cancer'.

## Values left as `not available`

- characteristics[dose]

## Open items / limitations

- Split by the reviewer's request: PXD062859-phospho.sdrf.tsv (120 STY runs) and PXD062859-proteome.sdrf.tsv (60 PRO runs) share source names because both come from one peptide sample per replicate; pairing by replicate index is an inference.
- F1/F3/F10 = FGF1/FGF3/FGF10 is inferred from tags; the paper describes only FGF7 (100 ng/mL). Dose of the other ligands is not stated (not available).
- Paper text says Q Exactive HF and gives resolution/fill times swapped vs the RAW method names; RAW headers (Orbitrap Exploris 480) are used. Collision energy 28 NCE is from the paper text only.
- Cellosaurus was unreachable during this session; age/sex/disease/sampling site from BTO:0001248. Passage number not stated.
- Known tool false positives: reconcile reports instrument mismatch (PRIDE says Q Exactive HF, RAW says Exploris 480).
- No exact PRIDE:0000550 child describes sequential elution from a TiO2 column; CHMO:0002305 'step-wise elution chromatography' (exists in OLS CHMO and in the PRIDE ontology import, outside PRIDE:0000550) is used. sdrf-tools check flags it as hallucinated because it searches only the PRIDE index; it also flags Gln->pyro-Glu (UNIMOD:28, exact label verified in OLS).
- Acquisition date is confounded with time point (40 min runs 20211118, 72 h runs 20211125); recorded here, not encoded as a column.
