# PXD060347-dia-proteome — report

DIA-PASEF proteome of the 135 SCAN-B ER+ primary breast tumours (27 ESR1 mutant, 108 ESR1 wild type).

- SDRF: `annotations/PXD060347-dia-proteome.sdrf.tsv`, 135 rows x 43 columns, sha256 `ee5d526aa2d37afdfc79c2dcc16376df3e3f9e2f904f4a6be5aabfe008ab2deb`
- Sources: 135; data files: 135
- Templates: ms-proteomics 2.0.0, human 1.1.0, clinical-metadata 1.0.0, oncology-metadata 1.0.0, dia-acquisition 1.1.0
- Status: REVIEW_PENDING (independent review not yet run; the producer did not review or approve this file)

## Groups

- ESR1 mutant: 27 rows
- ESR1 wild type: 108 rows

## Validation

- `parse_sdrf validate-sdrf`: exit 0 — Most seems to be fine. There were only warnings.
- `sdrf-tools structure`: exit 0 — Structure OK: acquisition, template declaration and column order are consistent.
- `sdrf-tools check`: exit 1 —   Row(s) [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40,
- `sdrf-tools score`: exit 0 —     - Missing comment[technical replicate]
- `sdrf-tools rules (sdrf-skills main, ms-proteomics 2.0.0)`: exit 0 — No finding: organism part and label follow the curation rules.
- `sdrf-tools reconcile`: exit 0 — PXD060347: every annotated value agrees with the deposit record.
- `sdrf-tools schema-check`: exit 0 — /home/thanadol/Documents/GitHub/NordicSDRF/.claude/worktrees/nordic5_20261229_0957/annotations/PXD060347-dia-proteome.evidence.json: valid evidence-manifest
- `sdrf-tools manifest-coverage`: exit 0 — Manifest covers every column with a value (27 column(s)).
- `parse_sdrf convert-openms`: exit 1 — ValueError: Error: Cannot read precursor mass tolerance: not available
- `OLS4 lookup of UNIMOD:765 (sdrf-tools check false positive)`: exit 0 — [('UNIMOD:765', 'Met-loss', 'http://purl.obolibrary.org/obo/UNIMOD_765')]
- `sdrf-tools provenance check (sdrf-skills main)`: exit 0 — /home/thanadol/Documents/GitHub/NordicSDRF/.claude/worktrees/nordic5_20261229_0957/annotations/PXD060347-dia-proteome.provenance.json: 1 entry for /home/thanado

Notes: `sdrf-tools check` on the DIA siblings reports UNIMOD:765 (Met-loss) as not found; OLS4 serves it as http://purl.obolibrary.org/obo/UNIMOD_765 with label Met-loss, and the checker builds a different IRI (false positive). `convert-openms` stops at the `not available` precursor tolerance, which no deposited file states.

## `not available` values

- comment[precursor mass tolerance]: 135 rows
- comment[isolation window width]: 135 rows
- characteristics[sex]: 11 rows
- characteristics[menopausal status]: 11 rows

## Limitations (from the evidence manifest)

- PXD060347 mixes 270 DIA-PASEF clinical runs and 240 DDA-PASEF spectral-library runs, and proteome and phosphoproteome layers with different search modifications. It is split into six siblings: PXD060347-dia-proteome (135), -dia-phospho (135), -dda-pool-proteome (48), -dda-pool-phospho (12), -dda-celllines-proteome (144), -dda-celllines-phospho (36). The pooled tumour library cannot share a file with the cell lines because characteristics[cell line] admits no reserved word.
- The PRIDE-deposited SDRF_FILE.txt was not consulted.
- 29 of the 135 SCAN-B samples are USED.IN.STUDY = NO in the metafile and absent from Supplementary Data 1 ("excluding samples due to poor MS data quality"). Their runs are deposited and searched, so they are kept and annotated from the deposited metafile.
- Deposited ages (Age.diagnosis) are all multiples of 5; they may be rounded for anonymisation. They are written as deposited.
- Sex is written only where a row-level source implies it (ESR1-mutant set described as female; recorded pre/post-menopausal status); 11 wild-type rows stay not available.
- sdrf-tools check reports UNIMOD:765 (Met-loss) as not found: its OLS lookup builds the IRI http://www.unimod.org/obo/unimod#UNIMOD:765, while OLS4 serves the term as http://purl.obolibrary.org/obo/UNIMOD_765 with label Met-loss (verified). The value is kept; this is a checker false positive.
- Raw headers (dataset.properties + metadata.json) were extracted per run from the 735 GB raw ZIP by HTTP range; see raw_summary.json for the runs covered.

## File mapping

Each run is deposited as `<stem>_d/<stem>.zip` inside a PRIDE ZIP; `comment[data file]` names the Bruker `<stem>.d` the inner ZIP holds. Every one of the 510 deposited runs is in exactly one PXD060347-* sibling.
