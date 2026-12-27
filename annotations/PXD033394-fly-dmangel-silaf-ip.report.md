# PXD033394-fly-dmangel-silaf-ip annotation report

- Dataset: PXD033394
- Title (PRIDE): Angel2 phosphatase activity is required for non-canonical mitochondrial RNA processing
- Paper: Clemente et al., Nat Commun 2022, PMID 36180430, DOI 10.1038/s41467-022-33368-9, PMC9525292
- Country context: Sweden
- Step 0.5: `datasets/PXD033394` and `sandbox/PXD033394` absent (HTTP 404). New annotation.
- Status: REVIEW_PENDING_EXTERNAL
- Model: Composer
- SDRF: `annotations/PXD033394-fly-dmangel-silaf-ip.sdrf.tsv`
- Rows: 8; columns: 33
- Templates: ms-proteomics@2.0.0, invertebrates@1.1.0
- `comment[sdrf version]`: v2.0.0
- Core template: NT=ms-proteomics;VV=v2.0.0

## Sample groups

SILAF IP of DmAngel from larval mitochondria. Label swap across experiments.

| source | file | label | genotype |
|---|---|---|---|
| DmSILAF-CTRL-1 | EXP1 | SILAC light | DmAngel overexpression |
| DmSILAF-FLAG-1 | EXP1 | SILAC heavy | DmAngel-FLAG overexpression |
| DmSILAF-FLAG-2 | EXP2 | SILAC light | DmAngel-FLAG overexpression |
| DmSILAF-CTRL-2 | EXP2 | SILAC heavy | DmAngel overexpression |
| DmSILAF-CTRL-3 | EXP3 | SILAC light | DmAngel overexpression |
| DmSILAF-FLAG-3 | EXP3 | SILAC heavy | DmAngel-FLAG overexpression |
| DmSILAF-FLAG-4 | EXP4 | SILAC light | DmAngel-FLAG overexpression |
| DmSILAF-CTRL-4 | EXP4 | SILAC heavy | DmAngel overexpression |

Factor: `factor value[genotype]`. Disease: normal on untagged overexpression, `not applicable` on FLAG overexpression. Organism part `larva`; sample material mitochondria. Strain white Dahomey. Sex `not available`.

## File mapping

- `20191210_HF2_11_Paula_AgaroseBeads_8187_EXP1.raw`
- `20191210_HF2_12_Paula_AgaroseBeads_8187_EXP2.raw`
- `20191210_HF2_13_Paula_AgaroseBeads_8187_EXP3.raw`
- `20191213_HF2_14_Paula_AgaroseBeads_8187_EXP4.raw`

`meta.txt` names EXP4 with the EXP1–EXP3 prefix `20191210_...`. The deposited RAW name `20191213_..._EXP4.raw` was kept.

## Acquisition

- Instrument: Q Exactive HF from RAW headers and PRIDE. Paper Methods name Orbitrap Fusion; the header wins.
- DDA, HCD, 30% NCE (paper)
- Lys-C
- DTT / IAA
- Modifications: Carbamidomethyl C; Label:13C(6) K variable
- Search tolerances: `not available`

## Validation

- parse_sdrf round 1: ERROR `30%` collision energy pattern
- parse_sdrf round 2 and current: warnings only (technical replicate missing; white Dahomey not in NCBITaxon); exit 0
- structure: OK
- rules: no finding; exit 0
- reconcile: MAJOR cleavage_agent_incomplete (PRIDE protocol concatenates trypsin and Lys-C); this split is Lys-C-only; exit 0
- convert-openms: FAIL, precursor tolerance `not available`

## Open items

- Paper vs RAW instrument conflict resolved to Q Exactive HF
- Search tolerances unrecorded
- Technical replicate column omitted
- Independent review pending external reviewer

## Sidecars

- `annotations/PXD033394-fly-dmangel-silaf-ip.validation.txt`
- `annotations/PXD033394-fly-dmangel-silaf-ip.evidence.json`
- `annotations/PXD033394-fly-dmangel-silaf-ip.provenance.json`
