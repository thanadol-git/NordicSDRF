# PXD022368-milk-powder annotation report

- Dataset: PXD022368 (Milking it? Assessing the degradation of ancient milk proteomes)
- Status: REVIEW_PASS (sibling; PXD contribution waits on remaining siblings)
- Sibling: commercial Sigma 70166 skim milk powder
- SDRF: annotations/PXD022368-milk-powder.sdrf.tsv
- Rows: 1; columns: 39
- Templates: ms-proteomics@2.0.0, vertebrates@1.1.0
- Templates chosen because the run is shotgun MS of bovine milk powder (Yorlab/Millipore biological source bovine milk for catalog 70166)

## Sample groups
- 1 milk-powder sample, label-free, Q Exactive HF, Lys-C then trypsin, TCEP/chloroacetamide, Carbamidomethyl search

## File mapping
- 20170327_QE7_nLC3_MEM_MILK_POWDER_01.raw → MilkPowder-70166 (filename + MaxQuant summary + Methods)

## Validation
- parse_sdrf validate-sdrf: warnings only (missing recommended comment[technical replicate]); exit 0
- structure: OK
- rules: no finding
- reconcile: MINOR Lys-C not named in PRIDE protocol; paper Methods name Lys-C then trypsin
- convert-openms: FAIL, precursor mass tolerance is not available (not deposited)

## Open items
- Independent review PASS on hash `d8c51964…`. Remaining minor items: unrecorded PRIDE Whole body disagreement; spurious Carbamidomethyl conflict; omitted supplements; disease `not applicable` vs preferred `normal`.
- Precursor tolerance not deposited
- Strain/breed and sex not available
- Do not contribute this sibling alone while the rest of PXD022368 is unresolved.
