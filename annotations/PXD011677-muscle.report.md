# PXD011677-muscle — SDRF annotation report

**Status:** Review gate PASSED (approved receipt bound to current sha256)

- SDRF: `annotations/PXD011677-muscle.sdrf.tsv` — 6 rows × 38 columns; sha256 `8c77f21eed69e8bb84196a74d3c5efb31f10b8bf6a39494726814b2d79a4722d`
- Templates: ms-proteomics + vertebrates v1.1.0
- Sources: 2 source names; 6 data files
- Evidence manifest: `annotations/PXD011677-muscle.evidence.json` (12 claims); validation log: `annotations/PXD011677-muscle.validation.txt` (1 round(s))

## Sample groups (factor values → rows)

- filter-aided sample preparation (FASP): 3
- protein aggregation capture (PAC): 3

## Validation (last round)

- `parse_sdrf validate-sdrf` exit 0
- `sdrf-tools structure` exit 0
- `sdrf-tools check` exit 0
- `sdrf-tools reconcile` exit 0
- `sdrf-tools schema-check` exit 0
- `sdrf-tools manifest-coverage` exit 0

## Independent review
- Verdict: **PASS** (reviewer: fresh-context subagent, `sdrf-adversarial-review`), artifact sha256 `8c77f21eed69e8bb84196a74d3c5efb31f10b8bf6a39494726814b2d79a4722d`
- Remaining findings:
  - [minor] source name, rows 1-6: manuscript.txt: 'Skeletal tissue protein extract was aliquated 6 times for triplicate analysis ... between FASP and PAC'.
  - [minor] source name, rows 1-6: sdrf-tools audit-existing finding source_name_convention (minor).
  - [minor] comment[technical replicate], rows 1-6: manuscript.txt: 'Each replicate was prepared and analyzed separately.'

## Values left as `not available`

- characteristics[developmental stage]
- characteristics[disease]
- characteristics[sex]
- characteristics[strain or breed]

## Open items / limitations

- sdrf-tools reconcile may report organism or instrument mismatches because PRIDE lists two organisms and two instruments for the whole project; each file holds one organism, and the instrument is set per RAW from RAW headers / file names (LUMOS1 = Orbitrap Fusion Lumos; QE3/QE5 = Q Exactive HF-X).
- Europe PMC REST returned HTTP 500 for this article; the full text was taken from NCBI PMC efetch (PMC6495262) and supplementary files from the Europe PMC supplementaryFiles endpoint.
- The deposit was split into four SDRFs (PXD011677 = HeLa, PXD011677-raw264 = RAW 264.7, PXD011677-muscle = mouse tissue, PXD011677-silac = U2OS SILAC AP-MS) because human/vertebrate templates and tissue/cell-line material cannot share one file. Together they cover all 163 deposited RAW files (101 digestion, 8 phospho, 22 secretome/base proteome, 6 tissue, 26 AP-MS).
