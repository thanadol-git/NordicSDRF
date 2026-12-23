# PXD064627-phospho — SDRF annotation report

**Status:** Review gate PASSED (approved receipt bound to current sha256)

- SDRF: `annotations/PXD064627-phospho.sdrf.tsv` — 71 rows × 58 columns; sha256 `be0bff7e14d6f060a6f945a5346b490563d9a0e52c992ac6241b56846b19d387`
- Templates: cell-lines v1.1.0 + clinical-metadata v1.0.0 + dia-acquisition v1.1.0 + human v1.1.0 + ms-proteomics v1.1.0
- Sources: 71 source names; 71 data files
- Evidence manifest: `annotations/PXD064627-phospho.evidence.json` (16 claims); validation log: `annotations/PXD064627-phospho.validation.txt` (1 round(s))

## Sample groups (factor values → rows)

- neutrophil | dexamethasone | 2 hour | DEX time course: 6
- neutrophil | dexamethasone | 24 hour | DEX time course: 6
- neutrophil | dexamethasone | 8 hour | DEX time course: 6
- neutrophil | not applicable | 0 hour | DEX time course: 6
- neutrophil | not applicable | 0 hour | PRED time course: 6
- neutrophil | prednisolone | 2 hour | PRED time course: 6
- neutrophil | prednisolone | 24 hour | PRED time course: 5
- neutrophil | prednisolone | 8 hour | PRED time course: 6
- promyelocyte | dexamethasone | 2 hour | DEX time course: 6
- promyelocyte | dexamethasone | 24 hour | DEX time course: 6
- promyelocyte | dexamethasone | 8 hour | DEX time course: 6
- promyelocyte | not applicable | 0 hour | DEX time course: 6

## Validation (last round)

- `parse_sdrf validate-sdrf` exit 0
- `sdrf-tools structure` exit 0
- `sdrf-tools check` exit 0
- `sdrf-tools reconcile` exit 0
- `sdrf-tools schema-check` exit 0
- `sdrf-tools manifest-coverage` exit 0

## Independent review
- Verdict: **PASS** (reviewer: fresh-context subagent, `sdrf-adversarial-review`), artifact sha256 `be0bff7e14d6f060a6f945a5346b490563d9a0e52c992ac6241b56846b19d387`
- Remaining findings:
  - [minor] characteristics[cell type] / factor value[cell type], 47 NLC rows: The paper treats NLCs as a neutrophil substitute that differs from primary neutrophils; the producer qualifies this in characteristics[phenotype]. Acceptable as is; optionally state the differentiation as characteristics[treatment] (e.g. 'DMSO differentiation 1.25% 4 day') so the cell-type term is n
  - [minor] characteristics[ancestry category], all rows: data/cl-annotations-db.tsv CVCL_0002 row; NCIT:C19433 '36-year-old Caucasian female'. Optional column; could be 'European' (HANCESTRO:0005) if the curation policy maps Caucasian.
  - [minor] comment[scan window lower limit]/comment[scan window upper limit]: dia-acquisition asks for the overall DIA m/z range; paper states only the full-scan range. Documented in manifest limitations; acceptable.
  - [minor] factor value[experiment] DEX vs PRED: RAW headers 20240914_..._Phospho_DEX_HL60_0h_01 and 241105_..._Phospho_NLC_PRED_0h_1. Optionally note the acquisition batch in a comment column.
  - [minor] comment[precursor mass tolerance]/comment[fragment mass tolerance]: Spectronaut directDIA+ uses dynamic tolerances; the value is honest. Downstream conversion users must supply tolerances.

## Values left as `not available`

- characteristics[ancestry category]
- characteristics[individual]
- comment[fragment mass tolerance]
- comment[precursor mass tolerance]

## Open items / limitations

- Cellosaurus (api.cellosaurus.org / www.cellosaurus.org) returned 503 or timed out on 2026-12-22/23; HL-60 metadata rests on OLS EFO:0002793 (xref RRID:CVCL_0002) and NCIT:C19433. EFO says 35-year-old, NCIT says 36-year-old; 36Y is kept (NCIT, and the previous curation).
- PRIDE protocol says 1% of each digest went to single-shot proteome, the paper says 10%; the SDRF records no injected mass, so the discrepancy does not affect any cell.
- comment[precursor mass tolerance]/comment[fragment mass tolerance] are not available (Spectronaut directDIA+); parse_sdrf convert-openms aborts on these, a known tool limitation.
- Scan window limits are the reported full-scan (MS1) range; the DIA precursor window range is not stated separately.
- Collision energy 25% NCE is read from the instrument method file name (nce25) in the RAW header, not from a stated value in the paper.
- Replicate cultures are separate wells of one cell line; the paper does not say whether they were independent passages or plated from one suspension. They are numbered as biological replicates 1..6 per group from file names.
- The 0 h controls carry compound and dose 'not applicable' and exposure duration '0 hour'; whether 0 h cells received vehicle is not stated.
- CL has no term for HL-60-derived neutrophil-like cells; CL:0000775 neutrophil is used, qualified by characteristics[phenotype].
- NLC PRED 24 h replicate 5 phospho RAW is not in the deposit (only 5 of 6); its proteome run is present.
