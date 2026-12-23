# PXD048325-HeLa — SDRF annotation report

**Status:** Review gate PASSED (approved receipt bound to current sha256)

- SDRF: `annotations/PXD048325-HeLa.sdrf.tsv` — 277 rows × 53 columns; sha256 `a711f45cd65f2edcdf45c3b4a9571e216f0f6adf4783e64cb318741045568300`
- Templates: ms-proteomics + human + cell-lines v1.1.0 + clinical-metadata v1.0.0
- Sources: 50 source names; 277 data files
- Evidence manifest: `annotations/PXD048325-HeLa.evidence.json` (18 claims); validation log: `annotations/PXD048325-HeLa.validation.txt` (2 round(s))

## Sample groups (factor values → rows)

- Evotip storage | 1 day on Evotip at 4 C | not applicable: 4
- Evotip storage | 1 day on Evotip at ambient temperature (23 C) | not applicable: 4
- Evotip storage | 2 days on Evotip at 4 C | not applicable: 4
- Evotip storage | 2 days on Evotip at ambient temperature (23 C) | not applicable: 4
- Evotip storage | 3 days on Evotip at 4 C | not applicable: 4
- Evotip storage | 3 days on Evotip at ambient temperature (23 C) | not applicable: 4
- Evotip storage | 6 days on Evotip at 4 C | not applicable: 4
- Evotip storage | 6 days on Evotip at ambient temperature (23 C) | not applicable: 4
- Evotip storage | not stored, injected on day of preparation | not applicable: 5
- anisomycin phospho time course | not applicable | 0 hour: 12
- anisomycin phospho time course | not applicable | 0.5 hour: 12
- anisomycin phospho time course | not applicable | 1 hour: 12
- anisomycin phospho time course | not applicable | 2 hour: 12
- plate reproducibility | not applicable | not applicable: 192

## Validation (last round)

- `parse_sdrf validate-sdrf` exit 0
- `sdrf-tools structure` exit 0
- `sdrf-tools check` exit 0
- `sdrf-tools reconcile` exit 0
- `sdrf-tools schema-check` exit 0
- `sdrf-tools manifest-coverage` exit 0

## Independent review
- Verdict: **PASS** (reviewer: fresh-context subagent, `sdrf-adversarial-review`), artifact sha256 `a711f45cd65f2edcdf45c3b4a9571e216f0f6adf4783e64cb318741045568300`
- Remaining findings:
  - [minor] source name 'HeLa digest (storage test)' (37 rows), characteristics[sample storage]: Per-source characteristic constancy check: only this source varies, in sample storage only.
  - [minor] factor value[experiment], all rows: Column profile: factor value[experiment] has 3 values; comment[experiment] has 4 values with different strings.
  - [minor] characteristics[ancestry category], characteristics[age], characteristics[sex]: The manifest limitations state that it was not re-fetched; reviewer curl to api.cellosaurus.org and www.cellosaurus.org returned HTTP 000.
  - [minor] characteristics[compound], characteristics[dose] for the 12 'HeLa control well' rows: manuscript.txt line 66.

## Values left as `not available`

- characteristics[individual]
- comment[fragment mass tolerance]
- comment[injection amount]
- comment[precursor mass tolerance]

## Open items / limitations

- Storage durations come from the acquisition dates in the file names; t4 = 6 days matches the paper's 'up to 6 days'.
- Not annotated: 36 Cells_Phos runs (10k 18, 20k/40k/60k 6 each) do not match the paper's stated triplicates, so the replicate structure cannot be recovered; 64 FH_SA_500ng_a-d_x/y runs (20230103) are not described in the paper or record.
- Anisomycin control (CTRL) is the 0 h, unstimulated condition; compound and dose are set to not applicable there.
- PXD048325 is split into a HeLa file (this) and a plasma file (PXD048325-plasma.sdrf.tsv) so that cell-lines columns need no 'not applicable' values.
- Anisomycin wells are treated as independent cultures (biological replicates 1..12); the paper calls them '12 replicate samples' without saying they came from separate seedings beyond one well each.
- Known tool false positives: reconcile may report an instrument mismatch (PRIDE lists only Exploris 480; Astral confirmed by RAW header); convert-openms aborts on 'not available' tolerances (Spectronaut dynamic tolerance).
- The 192 plate runs are 'two full plates of HeLa cell lysate' / '192 identical HeLa samples' from one lysate, so they share one source; plate number is in comment[experiment]. The storage test (acquired 2023-09, plates 2024-03) is kept as a separate source because nothing says it used the same lysate.
- Storage file 20230912_..._t0_5_nb.raw has an unexplained '_nb' suffix; it is annotated as the fifth t0 replicate. The authors' storage search file is named '..._n36.sne' while 37 storage runs are annotated (5 t0 + 32 stored), so one run may have been left out of their analysis.
- Ancestry 'African American' is taken from the Cellosaurus CVCL_0030 population field; the Cellosaurus site timed out during this session, so it was not re-fetched.
