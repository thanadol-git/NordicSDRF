# PXD064627-neutrophil — SDRF annotation report

**Status:** Review gate PASSED (approved receipt bound to current sha256)

- SDRF: `annotations/PXD064627-neutrophil.sdrf.tsv` — 20 rows × 49 columns; sha256 `7be32182f4e45a287d6c1cbcb376fe77f29620189bc47453c2543a5cb882ced6`
- Templates: clinical-metadata v1.0.0 + dia-acquisition v1.1.0 + human v1.1.0 + ms-proteomics v1.1.0
- Sources: 20 source names; 20 data files
- Evidence manifest: `annotations/PXD064627-neutrophil.evidence.json` (13 claims); validation log: `annotations/PXD064627-neutrophil.validation.txt` (1 round(s))

## Sample groups (factor values → rows)

- dexamethasone | 2 hour: 5
- dimethyl sulfoxide | 2 hour: 5
- not applicable | not applicable: 5
- prednisolone | 2 hour: 5

## Validation (last round)

- `parse_sdrf validate-sdrf` exit 0
- `sdrf-tools structure` exit 0
- `sdrf-tools check` exit 0
- `sdrf-tools reconcile` exit 0
- `sdrf-tools schema-check` exit 0
- `sdrf-tools manifest-coverage` exit 0

## Independent review
- Verdict: **PASS** (reviewer: fresh-context subagent, `sdrf-adversarial-review`), artifact sha256 `7be32182f4e45a287d6c1cbcb376fe77f29620189bc47453c2543a5cb882ced6`
- Remaining findings:
  - [minor] characteristics[culture medium] (absent): Paper: 'treated with 0.1% DMSO or GCs for 2 h at 37 °C, 5% CO2 in RPMI 1640/10% FBS'. Add the column with RPMI 1640 for DMSO/DEX/PRED rows and 'not applicable' for Fresh rows.
  - [minor] characteristics[dose] DMSO rows: Template units: mg/kg, uM, nM, mg, ug, mg/mL, ug/mL, mM. Value is faithful to the paper (0.1% v/v) and documented in limitations; acceptable as is.
  - [minor] characteristics[biological replicate], characteristics[individual]: Paper and PRIDE give no donor count; limitation disclosed in manifest. If authors confirm donor pairing, fill characteristics[individual] and align replicate numbering across conditions.
  - [minor] characteristics[compound] DEX/PRED rows: Paper: GCs 'added to cell culture medium at 1 µM concentration (final 0.1% DMSO)'. Optionally note vehicle in characteristics[treatment] or comment.
  - [minor] comment[scan window lower limit], comment[scan window upper limit]: Paper/PRIDE state only full scan range 380-980 for single-shot proteome; consistent with the 2 Th Astral method; disclosed in limitations.

## Values left as `not available`

- characteristics[age]
- characteristics[ancestry category]
- characteristics[developmental stage]
- characteristics[individual]
- characteristics[sex]
- comment[fragment mass tolerance]
- comment[precursor mass tolerance]

## Open items / limitations

- Cellosaurus (api.cellosaurus.org / www.cellosaurus.org) returned 503 or timed out on 2026-12-22/23; HL-60 metadata rests on OLS EFO:0002793 (xref RRID:CVCL_0002) and NCIT:C19433. EFO says 35-year-old, NCIT says 36-year-old; 36Y is kept (NCIT, and the previous curation).
- PRIDE protocol says 1% of each digest went to single-shot proteome, the paper says 10%; the SDRF records no injected mass, so the discrepancy does not affect any cell.
- comment[precursor mass tolerance]/comment[fragment mass tolerance] are not available (Spectronaut directDIA+); parse_sdrf convert-openms aborts on these, a known tool limitation.
- Scan window limits are the reported full-scan (MS1) range; the DIA precursor window range is not stated separately.
- Collision energy 25% NCE is read from the instrument method file name (nce25) in the RAW header, not from a stated value in the paper.
- Buffy-coat donor identity, number of donors and pairing of replicates across Fresh/DMSO/DEX/PRED are not reported; characteristics[individual] is not available and replicates are numbered 1..5 per condition from file names only.
- The buffy-coat neutrophil phosphoproteome described in the paper (Evosep Eno, Whisper Zoom 80 SPD, Zr-IMAC) is not part of this PRIDE deposit, so it is not annotated.
- Dose for DMSO is written as 0.1 % (v/v as stated in the paper); parse_sdrf warns because % is not in its unit list.
