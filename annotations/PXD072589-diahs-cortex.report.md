# PXD072589-diahs-cortex — SDRF annotation report

**Status:** Review gate PASSED (approved receipt bound to current sha256)

- SDRF: `annotations/PXD072589-diahs-cortex.sdrf.tsv` — 20 rows × 43 columns; sha256 `e8b469377051f429d178312561e0f192da1239346a78ef548d74ee070b06b1d7`
- Templates: NT=dia-acquisition;VV=v1.1.0 + NT=human;VV=v1.1.0 + NT=ms-proteomics;VV=v1.1.0
- Sources: 5 source names; 20 data files
- Evidence manifest: `annotations/PXD072589-diahs-cortex.evidence.json` (22 claims); validation log: `annotations/PXD072589-diahs-cortex.validation.txt` (2 round(s))

## Sample groups (factor values → rows)

- P12,000 pellet (12000 x g): 4
- P22,000 pellet (22000 x g): 4
- P5,000 pellet (5000 x g): 4
- S22,000 supernatant (cytosolic fraction): 4
- homogenate (total, before differential centrifugation): 4

## Validation (last round)

- `parse_sdrf validate-sdrf` exit 0
- `sdrf-tools structure` exit 0
- `sdrf-tools check` exit 1
- `sdrf-tools reconcile` exit 1
- `sdrf-tools schema-check` exit 0
- `sdrf-tools manifest-coverage` exit 0

## Independent review
- Verdict: **PASS** (reviewer: fresh-context subagent, `sdrf-adversarial-review`), artifact sha256 `e8b469377051f429d178312561e0f192da1239346a78ef548d74ee070b06b1d7`
- Remaining findings:
  - [minor] annotations/PXD072589-diahs-cortex.evidence.json: claims for organism, disease, scan window cite cello/dia and ALI-CO/FBO runs; harmless but could be trimmed to cortex scope.
  - [minor] characteristics[disease] all rows: Methods: tissue collected 'during surgeries for high-grade gliomas'; recorded only in manifest limitations.
  - [minor] comment[modification parameters] (Met-loss): OLS4 unimod search returns UNIMOD:765 'Met-loss'.

## Values left as `not available`

- characteristics[age]
- characteristics[ancestry category]
- characteristics[individual]
- characteristics[sex]
- comment[isolation window width]

## Open items / limitations

- Workflow replicates are recorded as technical replicates following the paper ('do not represent independent biological samples'); the S1 split replicate k of P5000/P12000/P22000/cytosolic probably derives from the same S1 aliquot k, but this pairing is not stated, so no preparation batch column is written.
- The homogenate (H) runs: the paper mentions one homogenate aliquot per preparation; the 3-4 H runs are treated as technical replicates of that aliquot (separate digests or injections not stated).
- Isolation window width for FBO day 100 and human cortex runs is not available: those .d.zip archives hold no method folder, and the paper only gives the 395.6-1020.6 range. ALI-CO day 90 windows are assumed equal to day 150 (paper: same DIA-PASEF method for 'The ALI-CO differential centrifugation fractions'); only one ALI-CO day 150 run's diaSettings was read.
- Instrument was read from analysis.tdf GlobalMetadata of one run per specimen (4 of 75 runs); all report timsTOF Pro serial 1854399.10419. Other runs assumed the same.
- N-terminal methionine excision (DIA-NN --met-excision) is encoded as Met-loss UNIMOD:765 variable at protein N-term; sdrf-tools check reports it as 'hallucinated' because its local table lacks UNIMOD:765, but OLS resolves UNIMOD:765 = Met-loss (known tool false positive).
- Dissociation method CID is inferred from the instrument type (timsTOF PASEF); not stated in the paper.
- Scope: this split covers the human label-free DIA-PASEF timsTOF runs of PXD072589; mouse (diamm) and TMT (tmt90, tmt150) runs are annotated in sibling PXD072589-* SDRFs. reconcile flags Mus musculus / Orbitrap Eclipse from the PRIDE record, which belong to those siblings.
- Subcellular fractions are custom characteristics[subcellular fraction] (no TERMS.tsv term); characteristics[enrichment process] is not used because differential centrifugation is subcellular fractionation, not an EFO:0009090 enrichment.
- reconcile (known record-level false positives): 'labelled_annotated_as_label_free' because the PRIDE record registers TMT for the sibling TMT splits, while these runs are label-free DIA ('Data Independent Acquisition (DIA) Workflow Using Label-Free Quantification of Proteins'); 'instrument_contradicted' because the protocol names the Orbitrap Exploris 480 used for the mouse P2/W8 sibling runs; for the cortex file 'run_names_name_another_organ' (brain vs cerebral cortex), where cerebral cortex is the more specific part of brain stated in the paper.
- Human cortex donor: age, sex and individual are not available (the paper gives none; tissue came from high-grade glioma surgery). Disease is 'normal' because the sample is non-tumorous tissue described as healthy; the donor's glioma diagnosis is not encoded as sample disease.
- Organoid runs are in sibling PXD072589-diahs (cell-lines template); this file holds the 20 human cortex runs only.
