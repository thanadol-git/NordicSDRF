# PXD060347-dda-pool-phospho — report

DDA-PASEF phospho spectral-library runs of the pooled flowthroughs, 12 enriched high-pH fractions.

- SDRF: `annotations/PXD060347-dda-pool-phospho.sdrf.tsv`, 12 rows x 34 columns, sha256 `3d5790c081b540641e46f74e82b8c35155484f255c28a7ecd5a5532fb54b52ba`
- Sources: 1; data files: 12
- Templates: ms-proteomics 2.0.0, human 1.1.0
- Status: REVIEW_PENDING (independent review not yet run; the producer did not review or approve this file)

## Groups

- (no factor): 12 rows

## Validation

- `parse_sdrf validate-sdrf`: exit 0 — Most seems to be fine. There were only warnings.
- `sdrf-tools structure`: exit 0 — Structure OK: acquisition, template declaration and column order are consistent.
- `sdrf-tools check`: exit 0 —   Status:            CLEAN
- `sdrf-tools score`: exit 0 —     - Missing comment[technical replicate]
- `sdrf-tools rules (sdrf-skills main, ms-proteomics 2.0.0)`: exit 0 — No finding: organism part and label follow the curation rules.
- `sdrf-tools reconcile`: exit 0 — PXD060347: every annotated value agrees with the deposit record.
- `sdrf-tools schema-check`: exit 0 — /home/thanadol/Documents/GitHub/NordicSDRF/.claude/worktrees/nordic5_20261229_0957/annotations/PXD060347-dda-pool-phospho.evidence.json: valid evidence-manifest
- `sdrf-tools manifest-coverage`: exit 0 — Manifest covers every column with a value (21 column(s)).
- `parse_sdrf convert-openms`: exit 1 — ValueError: Error: Cannot read precursor mass tolerance: not available
- `sdrf-tools provenance check (sdrf-skills main)`: exit 0 — /home/thanadol/Documents/GitHub/NordicSDRF/.claude/worktrees/nordic5_20261229_0957/annotations/PXD060347-dda-pool-phospho.provenance.json: 1 entry for /home/tha

Notes: `convert-openms` stops at the `not available` tolerances, which no deposited file states (no FragPipe parameter file).

## `not available` values

- comment[precursor mass tolerance]: 12 rows
- comment[fragment mass tolerance]: 12 rows

## Limitations (from the evidence manifest)

- PXD060347 mixes 270 DIA-PASEF clinical runs and 240 DDA-PASEF spectral-library runs, and proteome and phosphoproteome layers with different search modifications. It is split into six siblings: PXD060347-dia-proteome (135), -dia-phospho (135), -dda-pool-proteome (48), -dda-pool-phospho (12), -dda-celllines-proteome (144), -dda-celllines-phospho (36). The pooled tumour library cannot share a file with the cell lines because characteristics[cell line] admits no reserved word.
- The PRIDE-deposited SDRF_FILE.txt was not consulted.
- No factor value column: this sibling is one pooled library sample with no compared variable (expected no_factors advisory).
- FragPipe search parameters are not deposited; modifications are read from the deposited spectral library built from these runs (search output), tolerances are not available.

## File mapping

Each run is deposited as `<stem>_d/<stem>.zip` inside a PRIDE ZIP; `comment[data file]` names the Bruker `<stem>.d` the inner ZIP holds. Every one of the 510 deposited runs is in exactly one PXD060347-* sibling.
