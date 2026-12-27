# PXD022368-blank annotation report

- Dataset: PXD022368
- Status: REVIEW_PASS (sibling; PXD contribution waits on remaining siblings)
- Sibling: GASP extraction blank
- SDRF: annotations/PXD022368-blank.sdrf.tsv
- Rows: 1; columns: 35
- Templates: ms-proteomics@2.0.0
- No organism template: extraction blank has no organism

## Sample groups
- Extraction blank control, sample type blank

## File mapping
- QE0420_CSpeller_280515_GASP_Blank.raw → ExtractionBlank-GASP (Table 1, MOESM8, MQ)

## Validation
- parse_sdrf: warnings only; exit 0
- structure: OK
- rules: WARNING organism-part not applicable could not be classified
- reconcile: MAJOR instrument HF vs RAW Q Exactive; RAW used
- convert-openms: FAIL, precursor tolerance not available

## Open items
- Independent review PASS on hash `afa0d70b…`. Remaining minor items: instrument conflict.rejected includes the chosen RAW string; several supplements omitted from the manifest; precursor tolerance `not available` blocks convert-openms.
- Organism/part remain `not applicable` for this extraction blank; rules warn that organism could not be classified.
- Do not contribute this sibling alone while the rest of PXD022368 is unresolved.
