# PXD048325-plasma — SDRF annotation report

**Status:** Review gate PASSED (approved receipt bound to current sha256)

- SDRF: `annotations/PXD048325-plasma.sdrf.tsv` — 134 rows × 43 columns; sha256 `3e29821112a7557ac59c0f925c64523dc11ff51044805b7ee6f6d31e218e7752`
- Templates: ms-proteomics + human v1.1.0 + clinical-metadata v1.0.0
- Sources: 97 source names; 134 data files
- Evidence manifest: `annotations/PXD048325-plasma.evidence.json` (16 claims); validation log: `annotations/PXD048325-plasma.validation.txt` (1 round(s))

## Sample groups (factor values → rows)

- patient plasma | on treatment | 100 ng: 48
- patient plasma | pre-treatment | 100 ng: 48
- plasma load series | not applicable | 100 ng: 8
- plasma load series | not applicable | 250 ng: 8
- plasma load series | not applicable | 50 ng: 6
- plasma load series | not applicable | 500 ng: 8
- plasma load series | not applicable | 750 ng: 8

## Validation (last round)

- `parse_sdrf validate-sdrf` exit 0
- `sdrf-tools structure` exit 0
- `sdrf-tools check` exit 0
- `sdrf-tools reconcile` exit 0
- `sdrf-tools schema-check` exit 0
- `sdrf-tools manifest-coverage` exit 0

## Independent review
- Verdict: **PASS** (reviewer: fresh-context subagent, `sdrf-adversarial-review`), artifact sha256 `3e29821112a7557ac59c0f925c64523dc11ff51044805b7ee6f6d31e218e7752`
- Remaining findings:
  - [minor] characteristics[treatment] (absent), patient rows: Paper: 'immune therapy with checkpoint inhibitors as standard therapy'; Table 1 gives the drug mix only at cohort level.
  - [minor] factor value[experiment] vs comment[experiment]: README.adoc Factor Values rules.
  - [minor] characteristics[disease] rows 'plasma digest (load series)': Methods: 'Plasma samples for optimization were collected from anonymous healthy individuals'; Fig. 4 load series not explicitly tied to these donors.
  - [minor] file: Methods sample-collection paragraphs.

## Values left as `not available`

- characteristics[age]
- characteristics[ancestry category]
- characteristics[developmental stage]
- characteristics[individual]
- characteristics[sex]
- comment[fragment mass tolerance]
- comment[precursor mass tolerance]

## Open items / limitations

- The paper never states which file suffix (-1/-2) is the before-CPI sample. -1 = first (baseline, pre-treatment) and -2 = second (about 21 days after the first therapy, on treatment) is inferred from the sample index and the paper's 'first sample'/'second blood sample' wording. Patient 103's -1 sample exists only as the re-run '103-1_rerun2'.
- Per-patient sex, age, therapy (anti-PD1, anti-PD1/CTLA4, anti-CTLA4) and response are not deposited; Table 1 gives cohort summaries only.
- The plasma load series is assumed to use the healthy-donor optimization plasma ('normal'); the paper does not tie the load series to a named donor set.
- PXD048325 is split into a plasma file (this) and a HeLa file (PXD048325-HeLa.sdrf.tsv).
- Not annotated in either file: 36 Cells_Phos runs (10k 18, 20k/40k/60k 6 each) do not match the paper's stated triplicates; 64 FH_SA_500ng_a-d_x/y runs are not described in the paper or record.
- Known tool false positive: convert-openms aborts on 'not available' tolerances (Spectronaut dynamic tolerance).
