# PXD064627-proteome — SDRF annotation report

**Status:** Review gate PASSED (approved receipt bound to current sha256)

- SDRF: `annotations/PXD064627-proteome.sdrf.tsv` — 72 rows × 57 columns; sha256 `c1add8b90d83b34f7ed053bea4f7756727c462df9a2f62299005d14ac337f6d4`
- Templates: cell-lines v1.1.0 + clinical-metadata v1.0.0 + dia-acquisition v1.1.0 + human v1.1.0 + ms-proteomics v1.1.0
- Sources: 72 source names; 72 data files
- Evidence manifest: `annotations/PXD064627-proteome.evidence.json` (16 claims); validation log: `annotations/PXD064627-proteome.validation.txt` (1 round(s))

## Sample groups (factor values → rows)

- neutrophil | dexamethasone | 2 hour | DEX time course: 6
- neutrophil | dexamethasone | 24 hour | DEX time course: 6
- neutrophil | dexamethasone | 8 hour | DEX time course: 6
- neutrophil | not applicable | 0 hour | DEX time course: 6
- neutrophil | not applicable | 0 hour | PRED time course: 6
- neutrophil | prednisolone | 2 hour | PRED time course: 6
- neutrophil | prednisolone | 24 hour | PRED time course: 6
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
- Verdict: **PASS** (reviewer: fresh-context subagent, `sdrf-adversarial-review`), artifact sha256 `c1add8b90d83b34f7ed053bea4f7756727c462df9a2f62299005d14ac337f6d4`
- Remaining findings:
  - [minor] characteristics[cell type] and factor value[cell type], 48 NLC rows: Mitigated by characteristics[phenotype] 'neutrophil-like cell (HL-60 differentiated ...)' and cell line HL-60; no CL term for neutrophil-like cell exists.
  - [minor] comment[instrument], comment[collision energy], 24 NLC PRED rows: 20241105_HC_AST1_EVO7_30SPD_Proteome_Neutrophil_Buffy_Fresh_1.rawheader.txt shows Orbitrap Astral, 30SPD_240kMS1_3ms_2Th2p5ms_nce25 method.
  - [minor] comment[scan window lower limit]/[upper limit]: Disclosed in manifest limitations; plausible for narrow-window Astral DIA.
  - [minor] file: pride.json sampleProcessingProtocol vs manuscript Methods.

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
