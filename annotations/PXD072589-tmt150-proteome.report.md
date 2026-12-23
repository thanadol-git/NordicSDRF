# PXD072589-tmt150-proteome — SDRF annotation report

**Status:** Review gate PASSED (approved receipt bound to current sha256)

- SDRF: `annotations/PXD072589-tmt150-proteome.sdrf.tsv` — 240 rows × 49 columns; sha256 `2060a4aa7845031b862c4a9c797304c07cf5f51dbe6f36507b0c6a9e8497ac5e`
- Templates: NT=cell-lines;VV=v1.1.0 + NT=human;VV=v1.1.0 + NT=ms-proteomics;VV=v1.1.0
- Sources: 4 source names; 20 data files
- Evidence manifest: `annotations/PXD072589-tmt150-proteome.evidence.json` (18 claims); validation log: `annotations/PXD072589-tmt150-proteome.validation.txt` (5 round(s))

## Sample groups (factor values → rows)

- P12,000 pellet (12000 x g) | control: 60
- P12,000 pellet (12000 x g) | potassium chloride: 60
- P5,000 pellet (5000 x g) | control: 60
- P5,000 pellet (5000 x g) | potassium chloride: 60

## Validation (last round)

- `parse_sdrf validate-sdrf` exit 0
- `sdrf-tools structure` exit 0
- `sdrf-tools check` exit 0
- `sdrf-tools reconcile` exit 0
- `sdrf-tools schema-check` exit 0
- `sdrf-tools manifest-coverage` exit 0

## Independent review
- Verdict: **PASS** (reviewer: fresh-context subagent, `sdrf-adversarial-review`), artifact sha256 `2060a4aa7845031b862c4a9c797304c07cf5f51dbe6f36507b0c6a9e8497ac5e`
- Remaining findings:
  - [minor] comment[instrument], all rows: tmt150_raw_headers.tsv instrument_model; pride.json instruments; manuscript Methods LC-MS/MS.
  - [minor] characteristics[subcellular fraction], characteristics[treatment], characteristics[organoid type]: Manuscript 'Depolarization of Synaptosomal Fractions With High KCl'.
  - [minor] characteristics[treatment] / factor value[treatment]: tmt150_msf_studyfactors.tsv; manuscript TiO2 enrichment section.

## Values left as `not available`

- characteristics[age]
- characteristics[ancestry category]
- characteristics[passage number]

## Open items / limitations

- Split scope: this file covers the 20 ALICO day-150 TMTpro NonMod RAW files. With PXD072589-tmt150-phospho.sdrf.tsv it forms the tmt150 split (35 files); the other 161 deposited runs are in the diahs, diamm and tmt90 splits.
- The phospho and non-modified layers come from one TMT mix and share source names; they are sibling SDRFs because one file would repeat each (source, biological replicate, technical replicate, fraction, label) coordinate for fractions 1-15.
- Replicate model (dataset convention after the tmt90 review): the 3 channels per condition are separately processed aliquots of one S1 homogenate from a single ALI-CO preparation (paper: not independent biological samples), so they share one source name with biological replicate 1 and technical replicate 1; they differ only by comment[label]. The per-channel PD sample IDs (S1-S12) are listed in tmt150_msf_studyfactors.tsv. Aliquot pairing across conditions is not deposited.
- Instrument conflict: paper/PRIDE say Orbitrap Eclipse; all d150 RAW headers and the .msf say Orbitrap Fusion Lumos (header used). Collision energy 34 NCE from the header (paper: 35).
- Organoid culture day is in characteristics[sampling time]; characteristics[age] is not available (Cellosaurus donor stage: blastocyst); no material type column because organoid is not an allowed value (dataset-wide convention). Passage number not available (paper: 'max passage 40').
- characteristics[subcellular fraction] and characteristics[organoid type] are free-text characteristics named as in the sibling diahs split.
- The deposited search used Mascot only (Percolator); the paper also names SEQUEST HT, which is not in the deposited workflow.
- Treatment (control/KCl) of non-modified channels is taken from the phospho .msf of the same TMT mix; the non-modified .msf groups channels only by P5000/P12000.
- sdrf-tools reconcile reports instrument_contradicted (PRIDE prose names Orbitrap Exploris 480 for the mouse DIA runs and Eclipse for TMT); the d150 RAW headers settle Orbitrap Fusion Lumos. validate-sdrf warns 'No sample number identifier' and convert-openms notes no TA= for the N-term TMTpro rule; both are benign.
- The full .msf files (5.3 and 7.8 GB) were read by HTTP range requests of their SQLite pages (metadata tables only); extracts are in the tmt150_* evidence files.
