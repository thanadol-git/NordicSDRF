# PXD033394-fly-mitochondria-tmt annotation report

- Dataset: PXD033394
- Title (PRIDE): Angel2 phosphatase activity is required for non-canonical mitochondrial RNA processing
- Paper: Clemente et al., Nat Commun 2022, PMID 36180430, DOI 10.1038/s41467-022-33368-9, PMC9525292
- Country context: Sweden
- Step 0.5: `datasets/PXD033394` and `sandbox/PXD033394` absent (HTTP 404). New annotation.
- Status: REVIEW_PENDING_EXTERNAL
- Model: Composer
- SDRF: `annotations/PXD033394-fly-mitochondria-tmt.sdrf.tsv`
- Rows: 96; columns: 35
- Templates: ms-proteomics@2.0.0, invertebrates@1.1.0
- Invertebrates because the organism is Drosophila melanogaster
- `comment[sdrf version]`: v2.0.0
- Core template: NT=ms-proteomics;VV=v2.0.0

## Sample groups

| genotype | n | disease |
|---|---|---|
| wDah control | 4 | normal |
| DmAngel knockout | 4 | not applicable |

Factor: `factor value[genotype]`. Strain: white Dahomey. Developmental stage: larval stage. Sex: `not available`.

Organism part is `larva` because mitochondrion is not an UBERON/BTO term. Mitochondria are in `characteristics[sample material]`.

## File mapping

Eight sources × 12 high-pH fractions = 96 rows. Deposited names `20200530_HF2_01_Paula_TMT_F1.raw` through `F12.raw`.

Channel map from deposited `meta.txt` (126C interpreted as TMT126):

| label | condition | replicate |
|---|---|---|
| TMT126 | KO | 1 |
| TMT127N | CTRL | 1 |
| TMT127C | KO | 2 |
| TMT128N | CTRL | 2 |
| TMT128C | KO | 3 |
| TMT129N | CTRL | 3 |
| TMT129C | KO | 4 |
| TMT130N | CTRL | 4 |

Unused TMT130C and TMT131 were declared empty and are not emitted.

`meta.txt` repeats filename `..._TMT_F1.raw` on every fraction row. Deposited F1–F12 names were kept and mapped by the fraction column.

## Acquisition

- Instrument: Q Exactive HF
- DDA, HCD, 33% NCE
- Trypsin
- DTT / IAA
- High-pH reversed-phase fractionation
- Modifications: Carbamidomethyl C; TMT6plex K and N-terminus
- Search tolerances: `not available`

## Validation

- parse_sdrf round 1: ERROR `33%` collision energy pattern
- parse_sdrf round 2 and current: warnings only (technical replicate missing; white Dahomey not in NCBITaxon); exit 0
- structure: OK
- rules: no finding; exit 0
- reconcile: MAJOR cleavage_agent_incomplete (PRIDE protocol concatenates trypsin and Lys-C); this split is trypsin-only; exit 0
- convert-openms: FAIL, precursor tolerance `not available`

## Open items

- Search tolerances unrecorded
- Technical replicate column omitted (unknown)
- Organism part larva with sample material mitochondria
- Independent review pending external reviewer

## Sidecars

- `annotations/PXD033394-fly-mitochondria-tmt.validation.txt`
- `annotations/PXD033394-fly-mitochondria-tmt.evidence.json`
- `annotations/PXD033394-fly-mitochondria-tmt.provenance.json`
