# PXD060649-phospho — SDRF annotation report

**Status:** Review gate PASSED (approved receipt bound to current sha256)

- SDRF: `annotations/PXD060649-phospho.sdrf.tsv` — 72 rows × 54 columns; sha256 `7285737d54edf7d37936199579c55f79c4b33ff277cb1415a270612676231152`
- Templates: ms-proteomics + human + cell-lines + dia-acquisition v1.1.0 + clinical-metadata v1.0.0
- Sources: 36 source names; 72 data files
- Evidence manifest: `annotations/PXD060649-phospho.evidence.json` (13 claims); validation log: `annotations/PXD060649-phospho.validation.txt` (1 round(s))

## Sample groups (factor values → rows)

- HOIP (RNF31) knockout reconstituted with HOIP N102D | tumor necrosis factor | 15 minute: 6
- HOIP (RNF31) knockout reconstituted with HOIP N102D | tumor necrosis factor | 5 minute: 6
- HOIP (RNF31) knockout reconstituted with HOIP N102D | untreated | 15 minute: 6
- HOIP (RNF31) knockout reconstituted with HOIP N102D | untreated | 5 minute: 6
- HOIP (RNF31) knockout reconstituted with wild-type HOIP | tumor necrosis factor | 15 minute: 6
- HOIP (RNF31) knockout reconstituted with wild-type HOIP | tumor necrosis factor | 5 minute: 6
- HOIP (RNF31) knockout reconstituted with wild-type HOIP | untreated | 15 minute: 6
- HOIP (RNF31) knockout reconstituted with wild-type HOIP | untreated | 5 minute: 6
- HOIP (RNF31) knockout | tumor necrosis factor | 15 minute: 6
- HOIP (RNF31) knockout | tumor necrosis factor | 5 minute: 6
- HOIP (RNF31) knockout | untreated | 15 minute: 6
- HOIP (RNF31) knockout | untreated | 5 minute: 6

## Validation (last round)

- `parse_sdrf validate-sdrf` exit 0
- `sdrf-tools structure` exit 0
- `sdrf-tools check` exit 0
- `sdrf-tools reconcile` exit 0
- `sdrf-tools schema-check` exit 0
- `sdrf-tools manifest-coverage` exit 0

## Independent review
- Verdict: **PASS** (reviewer: fresh-context subagent, `sdrf-adversarial-review`), artifact sha256 `7285737d54edf7d37936199579c55f79c4b33ff277cb1415a270612676231152`
- Remaining findings:
  - [minor] characteristics[disease], all rows: cellosaurus_lookup_HCT116.txt: 'Disease: Colon carcinoma'; OLS MONDO:0002032 colon carcinoma exists. Correct but not maximally specific; change both sibling files together if adopted.
  - [minor] file (cell-lines recommended columns): sdrf-tools score flags cellosaurus name; paper: 'All HCT-116 cells were cultured in complete McCoy's 5 A (Modified) Medium'.
  - [minor] row for 20241126_..._KO_Ctrl_05min_d1_1.raw: Paper: run 'KO_Ctrl_05min_d1_1' was removed for low identifications; disclosed only in manifest limitations.
  - [minor] comment[experiment]: PRIDE sampleProcessingProtocol and paper Methods contain both bead names.

## Values left as `not available`

- characteristics[ancestry category]
- characteristics[individual]
- comment[fragment mass tolerance]
- comment[precursor mass tolerance]

## Open items / limitations

- Proteome and phosphoproteome runs of the same 36 dishes are split into two sibling SDRFs (PXD060649.sdrf.tsv: 72 proteome runs; PXD060649-phospho.sdrf.tsv: 72 phospho runs). They share source names because the phospho samples are IMAC enrichments of the same digests; in one file the (source, biological replicate, technical replicate, fraction, label) coordinate would repeat. The arms were also searched separately (DIA-NN vs Spectronaut). Each file has one enrichment value, so no enrichment factor is needed.
- Group assignment comes from file-name tokens (WT/KO/ND, Ctrl/TNF, 05min/15min, d1-d3). ND is read as HOIP N102D because the paper's groups are WT, KO and N102D; no sample sheet is deposited.
- _1/_2 are read as technical replicates (two Evotips/runs per digest); the paper does not describe duplicate injections explicitly.
- Untreated controls received fresh medium for the same 5 or 15 min; sampling time is set on controls as the time-matched harvest point.
- TNF dose 10 ng/mL is written as 0.01 ug/mL because the dose validator does not list ng/mL.
- RAW headers were read for 3 proteome and 2 phospho runs; instrument and DIA settings are assumed shared within each arm (one method file per arm).
- Tool notes: validate-sdrf warns that 'untreated' (template-recommended control value) and 'HCT 116' (Cellosaurus name) are not in the listed ontologies. convert-openms aborts on the 'not available' precursor mass tolerance (known tool limitation; the paper gives no tolerances). reconcile exits 0.
- The protocol names 'MagReSyn Zr-IMAC HP beads' and, in the plate layout, 'Ti-IMACHP beads'; comment[experiment] follows the first, explicit statement.
- The paper removed run KO_Ctrl_05min_d1_1 from the phospho analysis (few identifications); the RAW is deposited and kept here.
- Fixed Carbamidomethyl C is the Spectronaut default and is inferred; the paper lists only the variable modifications.
