# PXD015078-supernatant — SDRF annotation report

**Status:** Review gate PASSED (approved receipt bound to current sha256)

- SDRF: `annotations/PXD015078-supernatant.sdrf.tsv` — 12 rows × 36 columns; sha256 `0cf83fcd957d72a11675e6b151e306856536ee255626f43320eec705e22c04f3`
- Templates: ms-proteomics + plants v1.1.0 + clinical-metadata v1.0.0
- Sources: 12 source names; 12 data files
- Evidence manifest: `annotations/PXD015078-supernatant.evidence.json` (16 claims); validation log: `annotations/PXD015078-supernatant.validation.txt` (1 round(s))

## Sample groups (factor values → rows)

- gun1-102 knockout | lincomycin: 3
- gun1-102 knockout | untreated: 3
- wild type | lincomycin: 3
- wild type | untreated: 3

## Validation (last round)

- `parse_sdrf validate-sdrf` exit 0
- `sdrf-tools structure` exit 0
- `sdrf-tools check` exit 0
- `sdrf-tools reconcile` exit 0
- `sdrf-tools schema-check` exit 0
- `sdrf-tools manifest-coverage` exit 0

## Independent review
- Verdict: **PASS** (reviewer: fresh-context subagent, `sdrf-adversarial-review`), artifact sha256 `0cf83fcd957d72a11675e6b151e306856536ee255626f43320eec705e22c04f3`
- Remaining findings:
  - [minor] characteristics[treatment] / factor value[treatment], rows 1-3 and 7-9: parse_sdrf WARNING: Term: untreated ... not found in ncit;efo
  - [minor] characteristics[organism part], all rows: pride.json sampleProcessingProtocol 'Seedlings were grinded'; organismParts BTO:0000300; RAW '171208_Cot_WT1_Super'
  - [minor] file (sample material): PRIDE description: 'DDA ... analysis of cotyledons soluble fractions'
  - [minor] characteristics[disease], all rows: README.adoc: 'For healthy/control samples, use normal'
  - [minor] annotations/PXD015078-supernatant.evidence.json, dissociation-method claim: annotations/evidence/PXD015078/raw_headers.txt lists only method paths, file names and model

## Values left as `not available`

- none

## Open items / limitations

- PXD015078 is split into two SDRFs by sample prep, instrument and search modifications: -supernatant (12 RAW, Q Exactive HF) and -ftsh (24 RAW, Q Exactive); together they claim all 36 RAW files once. The supernatant (soluble extract) and FtsH (Laemmli total extract) samples are separate extractions (RAW dates 2017-12 vs 2016-12), so sources are not shared.
- Full text of the paper is not open in Europe PMC; values come from the PRIDE protocols, deposited .msf files and RAW headers.
- Lincomycin concentration and exact light regime are not recorded in the deposit, so they are not encoded.
- Organism part 'cotyledon' follows PRIDE organismParts, the description and the 'Cot_' RAW names; the protocol says material was ground 6-DAS seedlings, which at this stage are dominated by cotyledons.
- The deposited *_semi files (semi-tryptic re-searches of the same RAW files) add no rows.
- Known tool behaviour: parse_sdrf warns that 'untreated' is not an NCIT/EFO term; it is the value the clinical-metadata template recommends for controls.
