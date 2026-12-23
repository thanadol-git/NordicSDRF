# PXD072589-diamm — SDRF annotation report

**Status:** Review gate PASSED (approved receipt bound to current sha256)

- SDRF: `annotations/PXD072589-diamm.sdrf.tsv` — 56 rows × 44 columns; sha256 `c40b8e4afab76dc03b70b5390347bacbb2829bbac7ce7d41764d27d3c457d923`
- Templates: NT=dia-acquisition;VV=v1.1.0 + NT=ms-proteomics;VV=v1.1.0 + NT=vertebrates;VV=v1.1.0
- Sources: 14 source names; 56 data files
- Evidence manifest: `annotations/PXD072589-diamm.evidence.json` (31 claims); validation log: `annotations/PXD072589-diamm.validation.txt` (3 round(s))

## Sample groups (factor values → rows)

- adult | Mouse W8 Percoll density gradient synaptosome enrichment | P1 pellet (800 x g): 4
- adult | Mouse W8 Percoll density gradient synaptosome enrichment | Percoll gradient F3 layer: 4
- adult | Mouse W8 Percoll density gradient synaptosome enrichment | Percoll gradient F4 layer: 4
- adult | Mouse W8 Percoll density gradient synaptosome enrichment | homogenate (total, before Percoll gradient): 4
- adult | Mouse W8 serial differential centrifugation synaptosome enrichment | P12,000 pellet (12000 x g): 4
- adult | Mouse W8 serial differential centrifugation synaptosome enrichment | P22,000 pellet (22000 x g): 4
- adult | Mouse W8 serial differential centrifugation synaptosome enrichment | P5,000 pellet (5000 x g): 4
- adult | Mouse W8 serial differential centrifugation synaptosome enrichment | S22,000 supernatant (cytosolic fraction): 4
- adult | Mouse W8 serial differential centrifugation synaptosome enrichment | homogenate (total, before differential centrifugation): 4
- neonate | Mouse P2 serial differential centrifugation synaptosome enrichment | P12,000 pellet (12000 x g): 4
- neonate | Mouse P2 serial differential centrifugation synaptosome enrichment | P22,000 pellet (22000 x g): 4
- neonate | Mouse P2 serial differential centrifugation synaptosome enrichment | P5,000 pellet (5000 x g): 4
- neonate | Mouse P2 serial differential centrifugation synaptosome enrichment | S22,000 supernatant (cytosolic fraction): 4
- neonate | Mouse P2 serial differential centrifugation synaptosome enrichment | homogenate (total, before differential centrifugation): 4

## Validation (last round)

- `parse_sdrf validate-sdrf` exit 0
- `sdrf-tools structure` exit 0
- `sdrf-tools check` exit 1
- `sdrf-tools reconcile` exit 1
- `sdrf-tools schema-check` exit 0
- `sdrf-tools manifest-coverage` exit 0

## Independent review
- Verdict: **PASS** (reviewer: fresh-context subagent, `sdrf-adversarial-review`), artifact sha256 `c40b8e4afab76dc03b70b5390347bacbb2829bbac7ce7d41764d27d3c457d923`
- Remaining findings:
  - [minor] evidence.json limitations[0]: glob annotations/PXD072589*.sdrf.tsv
  - [minor] evidence.json limitations (Percoll P1): SDRF rows 53-56 characteristics[subcellular fraction]
  - [minor] comment[isolation window width] rows 1-40: Only the first 400 kB of RAW headers were scanned.

## Values left as `not available`

- characteristics[sex]
- comment[isolation window width]

## Open items / limitations

- Scope: this SDRF is the diamm split of PXD072589 (56 of 196 deposited run files: mouse P2/W8 differential centrifugation on Orbitrap Exploris 480 and mouse W8 Percoll on timsTOF Pro). Sibling SDRFs PXD072589-diahs, -diahs-cortex, -tmt90-proteome, -tmt90-phospho, -tmt150-proteome and -tmt150-phospho cover the other 140 files.
- Replicate model: the paper calls the 3-4 replicates technical and says each tissue type came from a single preparation, so biological replicate = 1 everywhere. The number of animals pooled into the P2 and W8 preparations is not stated; no pooled-sample claim is made.
- Whether the W8 differential-centrifugation and W8 Percoll preparations came from the same or different animals is not stated ('used for either ... or ...'); they are separate sources with separate homogenates.
- Percoll P1 fraction: the Percoll methods paragraph does not name a P1 pellet; the value 'P1 pellet (800 x g)' is taken from the file names (Mouse_Percoll_W8_P1_*) and the 800 x g step described there. The 4 P1 runs are deposited but are not columns in Mouse_W8_Percoll_results.pg_matrix.tsv (12 runs: H, F3, F4).
- Percoll .d.zip files were renamed for deposit: pg_matrix columns read Mouse_W8_Percoll_<frac>_<rep>_<run>.d while files are Mouse_Percoll_W8_<frac>_<rep>_<run>.d.zip; run numbers (e.g. 4479) match.
- RAW header sample names differ from deposited names for 3 Exploris runs: Mouse_DIA_P2_Cytosolic_2.raw header reads MouseSyn_P2_S22000_4 (same as Cytosolic_4, different sequence row 45 vs 62), Mouse_DIA_W8_P22000_3.raw reads MouseSyn_W8_S22000_3 (same as Cytosolic_3, rows 54 vs 89), and Mouse_DIA_P2_P5000_2/_4 read MouseSyn_P2_5000_*. The deposited names are used because the authors' DIA-NN outputs use them and pg_matrix protein-level correlation places every run in the fraction its file name states (e.g. W8_P22000_3 mean r 0.987 with P22000 vs 0.918 with the next group); stated as an inference from deposited data.
- Paper is internally inconsistent on the mouse P2/W8 instrument (one passage lists them with the timsTOF Pro runs, another says Orbitrap Exploris 480); all 40 RAW headers say Orbitrap Exploris 480. timsTOF metadata was read from 2 of the 16 .d.zip files (P1_1, F4_3); the rest are assumed to match (same run-number series 4446-4535 and the same DIA-NN search).
- W8 brains had the cerebellum removed ('removing the cerebellum from adult individuals'); organism part is 'brain' for both stages since UBERON has no simple 'brain without cerebellum' term.
- Exploris DIA isolation window width not available (not stated in the paper; instrument method text not reached in the RAW header range read).
- characteristics[age] is not a vertebrates-template column; it is kept as an extra column (2D / 8W) to record the paper's ages next to developmental stage.
- Known tool behaviour: reconcile may flag organism (PRIDE lists human and mouse) and instrument (PRIDE lists Orbitrap Eclipse and timsTOF Pro, not Exploris 480); both are expected for this split.
- sdrf-tools check reports 'Met-loss' (UNIMOD:765) as hallucinated, and sdrf-tools verify fails for UNIMOD:4/35/765 alike; OLS search (sdrf-tools ols 'Met-loss' --ontology unimod) returns UNIMOD:765 Met-loss, so this is a tool false positive. Met-loss is kept because the paper enables 'N-terminal methionine (M) excision' in DIA-NN.
- sdrf-tools reconcile reports labelled_annotated_as_label_free because PRIDE lists TMT as the project quantification method; TMT applies only to the sibling -tmt90/-tmt150 splits; these 56 mouse runs are label-free DIA per the paper.
- The dia-acquisition validator in the installed sdrf-pipelines accepts only one value in comment[proteomics data acquisition method] and rejects the NT=;AC= form, so that column holds the bare 'Data-independent acquisition' on every row and the diaPASEF variant is recorded in comment[dia method] (bare label diaPASEF).
- Conventions shared with the sibling PXD072589-diahs SDRFs: characteristics[subcellular fraction] wording for the differential-centrifugation fractions, timsTOF dissociation CID (MS:1000133), bare 'diaPASEF' in comment[dia method], assay name = file name without .zip/.raw.
