# PXD033394-mouse-heart-tmt annotation report

- Dataset: PXD033394
- Title (PRIDE): Angel2 phosphatase activity is required for non-canonical mitochondrial RNA processing
- Paper: Clemente et al., Nat Commun 2022, PMID 36180430, DOI 10.1038/s41467-022-33368-9, PMC9525292
- Country context: Sweden
- Step 0.5: `datasets/PXD033394` and `sandbox/PXD033394` absent (HTTP 404). New annotation.
- Status: REVIEW_PENDING_EXTERNAL
- Model: Composer
- SDRF: `annotations/PXD033394-mouse-heart-tmt.sdrf.tsv`
- Rows: 6; columns: 32
- Templates: ms-proteomics@2.0.0, vertebrates@1.1.0
- Vertebrates because the organism is Mus musculus
- `comment[sdrf version]`: v2.0.0
- Core template: NT=ms-proteomics;VV=v2.0.0

## Sample groups

| genotype | n | disease |
|---|---|---|
| Angel2 wild type | 3 | normal |
| Angel2 knockout | 3 | not applicable |

Factor: `factor value[genotype]`. Sex is `not available` (males and females were not mapped per sample). Strain: C57BL/6N. Organism part: heart. Developmental stage: adult.

## File mapping

One unfractionated RAW file: `20200831_HF2_03_Paula_200625_heart_TMT.raw`

Channel map from deposited `meta.txt` (TMT-10plex, six occupied channels):

| label | condition | replicate |
|---|---|---|
| TMT126 | CTRL | 1 |
| TMT127C | KO | 1 |
| TMT128C | KO | 2 |
| TMT129C | CTRL | 2 |
| TMT130C | CTRL | 3 |
| TMT131 | KO | 3 |

Unused channels 127N/128N/129N/130N were declared empty in `samples.tsv` and are not emitted.

## Acquisition

- Instrument: Q Exactive HF (RAW header and PRIDE)
- DDA, HCD, 33% NCE (paper)
- Trypsin digest
- Reduction and alkylation: `not available` (unstated for mouse heart)
- Modifications: TMT6plex on K and N-terminus
- Search tolerances: `not available`

## Validation

- parse_sdrf round 1: ERROR `33%` collision energy pattern
- parse_sdrf round 2 and current: warnings only (technical replicate missing; C57BL/6N not in NCBITaxon); exit 0
- structure: OK
- rules: no finding; exit 0
- reconcile: MAJOR cleavage_agent_incomplete (PRIDE protocol concatenates trypsin and Lys-C); this split is trypsin-only; exit 0
- convert-openms: FAIL, precursor tolerance `not available`

## Open items

- Search tolerances and full modification lists unrecorded
- Mouse heart reduction/alkylation unstated
- Per-sample sex unmapped
- Technical replicate column omitted (unknown)
- Independent review pending external reviewer

## Sidecars

- `annotations/PXD033394-mouse-heart-tmt.validation.txt`
- `annotations/PXD033394-mouse-heart-tmt.evidence.json`
- `annotations/PXD033394-mouse-heart-tmt.provenance.json`
