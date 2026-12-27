# PXD022368-limescale annotation report

- Dataset: PXD022368
- Status: REVIEW_PASS (sibling; PXD contribution waits on remaining siblings)
- Sibling: GASP limescale 11287
- SDRF: annotations/PXD022368-limescale.sdrf.tsv
- Rows: 1; columns: 36
- Templates: ms-proteomics@2.0.0
- No organism template: limescale is a mineral pipe deposit with no identified organism

## Sample groups
- Hungate York limescale, 102.1 mg
- Organism and organism part not applicable; identity in characteristics[sample material]

## File mapping
- QE0420_CSpeller_280515_GASP_11287.raw → Limescale-11287

## Validation
- parse_sdrf: warnings only; exit 0
- structure: OK
- rules: WARNING organism-part not applicable could not be classified
- reconcile: MAJOR instrument HF vs RAW Q Exactive; RAW used
- convert-openms: FAIL, precursor tolerance not available

## Open items
- Independent review PASS on hash `8e0d613f…`. Remaining minor items: sample type could be environmental sample; modification claims cover only the fixed Propionamide cell.
- No UBERON/BTO term for limescale
- Do not contribute this sibling alone while the rest of PXD022368 is unresolved.
