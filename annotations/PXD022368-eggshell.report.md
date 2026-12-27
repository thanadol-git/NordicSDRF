# PXD022368-eggshell annotation report

- Dataset: PXD022368
- Status: REVIEW_PASS (sibling; PXD contribution waits on remaining siblings)
- Sibling: GASP ostrich eggshell ES001
- SDRF: annotations/PXD022368-eggshell.sdrf.tsv
- Rows: 1; columns: 41
- Templates: ms-proteomics@2.0.0, vertebrates@1.1.0
- Vertebrates because the organism is Struthio kakesiensis

## Sample groups
- ES001 Laetoli ostrich eggshell, 89.8 mg

## File mapping
- QE0420_CSpeller_280515_GASP_ES001.raw → ES001

## Validation
- parse_sdrf: warnings only; exit 0
- structure: OK
- rules: no finding
- reconcile: MAJOR instrument HF vs RAW Q Exactive; RAW used
- convert-openms: FAIL, precursor tolerance not available

## Open items
- Independent re-review PASS on hash `a3298d60…` after documenting GASP-only scope. Remaining minor items: unrecorded PRIDE organism/part disagreements; milk-powder Sigma unavailable entries attached to this sibling.
- Developmental stage, strain, sex not available
- GASP reduction reagent not named
- Do not contribute this sibling alone while dental-calculus and the FASP runs remain unresolved.
