# PXD072589-tmt90-proteome — SDRF annotation report

**Status:** Review gate PASSED (approved receipt bound to current sha256)

- SDRF: `annotations/PXD072589-tmt90-proteome.sdrf.tsv` — 180 rows × 46 columns; sha256 `95f093f1af6280b63a50064a9e1d868dbd23c5316e419370cc1b45bcfb9be3d6`
- Templates: NT=cell-lines;VV=v1.1.0 + NT=human;VV=v1.1.0 + NT=ms-proteomics;VV=v1.1.0
- Sources: 4 source names; 15 data files
- Evidence manifest: `annotations/PXD072589-tmt90-proteome.evidence.json` (20 claims); validation log: `annotations/PXD072589-tmt90-proteome.validation.txt` (4 round(s))

## Sample groups (factor values → rows)

- P12,000 pellet (12000 x g, 20 min) | control: 45
- P12,000 pellet (12000 x g, 20 min) | potassium chloride: 45
- P5,000 pellet (5000 x g, 10 min) | control: 45
- P5,000 pellet (5000 x g, 10 min) | potassium chloride: 45

## Validation (last round)

- `parse_sdrf validate-sdrf` exit 0
- `sdrf-tools structure` exit 0
- `sdrf-tools check` exit 0
- `sdrf-tools reconcile` exit 0
- `sdrf-tools schema-check` exit 0
- `sdrf-tools manifest-coverage` exit 0

## Independent review
- Verdict: **PASS** (reviewer: fresh-context subagent, `sdrf-adversarial-review`), artifact sha256 `95f093f1af6280b63a50064a9e1d868dbd23c5316e419370cc1b45bcfb9be3d6`
- Remaining findings:
  - [minor] comment[instrument] / validation log: Paper: Exploris 480 used only for mouse label-free DIA; TMT samples ran on Orbitrap Eclipse, confirmed by RAW headers.
  - [minor] characteristics[material type] (absent): TERMS material type is fixed vocabulary; column is not required by the active templates (validators pass).

## Values left as `not available`

- characteristics[age]
- characteristics[ancestry category]

## Open items / limitations

- Split scope: this file covers only the 15 ALICO_D90_Stim_NM_HpHF RAW files. Together with PXD072589-tmt90-phospho.sdrf.tsv (15 files) it forms the tmt90 split (30 files); the other 166 deposited runs are in the diahs, diamm and tmt150 splits.
- The TiO2 phospho and flow-through (non-modified) layers come from one TMT mix and share source names; they are separate sibling SDRFs because one file would repeat each (source, biological replicate, technical replicate, fraction, label) coordinate.
- Treatment for the non-modified channels comes from the phospho .msf (same mix); the non-modified .msf groups the channels only by P5000/P12000.
- Organoid culture day is in characteristics[sampling time] (90 day); characteristics[age] is not available (donor stage blastocyst per Cellosaurus); no material type column because organoid is not an allowed value (dataset-wide convention with the diahs split).
- characteristics[subcellular fraction] is a free-text characteristic (no TERMS column for a centrifugation pellet), named as in the sibling diahs split.
- The search used Mascot only (Percolator, IMP-ptmRS for phospho); the paper also names SEQUEST HT, which does not appear in the deposited workflow.
- sdrf-tools check / validate-sdrf may flag the free-text subcellular fraction and comment[specimen] columns as non-ontology; these are intentional.
- The paper says non-modified samples were run in SPS-MS3 mode with 0.8 Da fragment tolerance; the deposited NM RAW headers show Orbitrap MS2 only (50K, NCE 34), and the deposited .msf used 0.05 Da. The SDRF follows the deposited files.
- Replicate structure: the paper's 3 split/stimulation (technical) replicates per condition are the 3 TMT channels (126/127N/127C = aliquot 1/2/3 of P5000 control (PD S1/S2/S3); 128N/128C/129N = aliquot 1/2/3 of P5000 KCl (S4/S5/S6); 129C/130N/130C = aliquot 1/2/3 of P12000 control (S7/S8/S9); 131N/131C/132N = aliquot 1/2/3 of P12000 KCl (S10/S11/S12)). They share one source name, biological replicate 1 and comment[technical replicate] 1; the aliquot is given by comment[label] and the S1-S12 assay-name suffix. Technical replicate is kept constant per RAW file because the repository corpus audit flags varying values within one data file as techrep_varies_within_file (major); this follows the repository rule, not the SDRF specification. Control/KCl pairing between aliquots is not deposited.
