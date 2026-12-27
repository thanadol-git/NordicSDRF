# PXD022368-dental-calculus annotation report

- Dataset: PXD022368
- Status: REVIEW_FAILED
- Sibling: GASP-extracted human dental calculus
- SDRF: annotations/PXD022368-dental-calculus.sdrf.tsv
- Digest: b020647c57fbe8a67ced15b465704dcd86c5627e43ab7df7cec35b0efeb3cab9
- Model: Composer
- Rows: 3; columns: 42
- Templates: ms-proteomics@2.0.0, human@1.1.0
- comment[sdrf version]: v2.0.0
- Human template because the samples are Homo sapiens dental calculus

## Repair of independent FAIL

Finding 1:0 organism_part: set-not-available. Live OLS exact search of UBERON and BTO has no dental calculus term. Lexical search returns dental plaque, whose definition is uncalcified film and states that calcified plaque forms dental calculus. characteristics[organism part] rows 1-3 are now `not available`. characteristics[sample material] remains `dental calculus`.

Finding 1:1 evidence_manifest: fixed. Instrument conflict rejected now lists only PRIDE `Q Exactive HF`. Modification conflict rejected now lists only the paper sentence that experimental files used FASP settings.

Finding 1:2 search_settings: rejected. GASP parameters.txt, the paper, and the PRIDE protocol give no dataset-specific numeric precursor ppm. `comment[precursor mass tolerance]` remains `not available`. MaxQuant defaults and observed mass errors were not used.

## Sample groups
- SK358 / 8786, SK520 / 8836, Dental Calculus C / 8756
- Organism part not available; sample material dental calculus

## File mapping
- QE0420_CSpeller_280515_GASP_8786.raw → SK358 (Table 1, MOESM8, MQ)
- QE0420_CSpeller_280515_GASP_8836.raw → SK520
- QE0420_CSpeller_280515_GASP_8756.raw → Dental Calculus C (MOESM8/MQ/RAW). Table 1 SK245 (8753) rejected; individual not available
- FASP RAW files remain unannotated in this sibling

## Validation
- parse_sdrf 2.0.0 validate-sdrf -t ms-proteomics -t human: warnings only; EXIT:0
- structure: OK; EXIT:0
- check: CLEAN 16/16; EXIT:0
- rules: BLOCKER organism-part not available on rows 1-3; EXIT:1
- reconcile: MAJOR instrument HF in protocol vs Q Exactive in RAW header; RAW header used; EXIT:0
- convert-openms: FAIL, precursor tolerance not available; EXIT:1
- schema-check evidence-manifest: valid; EXIT:0
- manifest-coverage: EXIT:0
- manifest-scope: EXIT:0

## not available
- characteristics[organism part] rows 1-3
- characteristics[ancestry category], age, sex rows 1-3
- characteristics[individual] row 3
- comment[precursor mass tolerance] rows 1-3
- comment[reduction reagent] rows 1-3

## Open items
- Independent re-review FAIL on hash `b020647c…`. Open blocker: organism part `not available`. Open important: FASP calculus RAW files unclaimed.
- Corpus rules block contribution while organism part is not available; curator judgement required
- convert-openms cannot convert these files without a numeric precursor tolerance
- Individual ID for 8756 unresolved
- Age, sex, ancestry not available
- GASP reduction reagent not named
- Unattended stop after two failed rounds. Not contributed.
