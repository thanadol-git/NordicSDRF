# PXD072589-diahs — SDRF annotation report

**Status:** Review gate PASSED (approved receipt bound to current sha256)

- SDRF: `annotations/PXD072589-diahs.sdrf.tsv` — 55 rows × 51 columns; sha256 `ae2b64e5773c15d870dcfdc1722f5acc3c8bfac789ba1a22a26fad9723ac3ca4`
- Templates: NT=cell-lines;VV=v1.1.0 + NT=dia-acquisition;VV=v1.1.0 + NT=human;VV=v1.1.0 + NT=ms-proteomics;VV=v1.1.0
- Sources: 15 source names; 55 data files
- Evidence manifest: `annotations/PXD072589-diahs.evidence.json` (24 claims); validation log: `annotations/PXD072589-diahs.validation.txt` (2 round(s))

## Sample groups (factor values → rows)

- air-liquid interface cerebral organoid (ALI-CO) | 150 day | P12,000 pellet (12000 x g): 4
- air-liquid interface cerebral organoid (ALI-CO) | 150 day | P22,000 pellet (22000 x g): 4
- air-liquid interface cerebral organoid (ALI-CO) | 150 day | P5,000 pellet (5000 x g): 4
- air-liquid interface cerebral organoid (ALI-CO) | 150 day | S22,000 supernatant (cytosolic fraction): 4
- air-liquid interface cerebral organoid (ALI-CO) | 150 day | homogenate (total, before differential centrifugation): 4
- air-liquid interface cerebral organoid (ALI-CO) | 90 day | P12,000 pellet (12000 x g): 3
- air-liquid interface cerebral organoid (ALI-CO) | 90 day | P22,000 pellet (22000 x g): 3
- air-liquid interface cerebral organoid (ALI-CO) | 90 day | P5,000 pellet (5000 x g): 3
- air-liquid interface cerebral organoid (ALI-CO) | 90 day | S22,000 supernatant (cytosolic fraction): 3
- air-liquid interface cerebral organoid (ALI-CO) | 90 day | homogenate (total, before differential centrifugation): 3
- dorsal forebrain organoid (FBO) | 100 day | P12,000 pellet (12000 x g): 4
- dorsal forebrain organoid (FBO) | 100 day | P22,000 pellet (22000 x g): 4
- dorsal forebrain organoid (FBO) | 100 day | P5,000 pellet (5000 x g): 4
- dorsal forebrain organoid (FBO) | 100 day | S22,000 supernatant (cytosolic fraction): 4
- dorsal forebrain organoid (FBO) | 100 day | homogenate (total, before differential centrifugation): 4

## Validation (last round)

- `parse_sdrf validate-sdrf` exit 0
- `sdrf-tools structure` exit 0
- `sdrf-tools check` exit 1
- `sdrf-tools reconcile` exit 1
- `sdrf-tools schema-check` exit 0
- `sdrf-tools manifest-coverage` exit 0

## Independent review
- Verdict: **PASS** (reviewer: fresh-context subagent, `sdrf-adversarial-review`), artifact sha256 `ae2b64e5773c15d870dcfdc1722f5acc3c8bfac789ba1a22a26fad9723ac3ca4`
- Remaining findings:
  - [minor] characteristics[organoid type], characteristics[subcellular fraction] and matching factor values: README 'Extending Templates' asks for ontology-backed column names; OLS has MeSH 'Subcellular Fractions' (mesh:D013347) and NCIT:C172259 Organoid. Validators accept the columns; consider aligning names when a term exists.
  - [minor] comment[isolation window width] rows for ALICO_D90 (21-35): Same method name and paper says same DIA-PASEF method; reading one D90 diaSettings would make it direct.
  - [minor] manifest limitations (scope): Not a defect of this file; ensure the tmt150 SDRF lands before the dataset is considered complete.

## Values left as `not available`

- characteristics[age]
- characteristics[ancestry category]
- characteristics[passage number]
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
- Organoids and human cortex tissue are split into PXD072589-diahs (55 organoid runs, cell-lines template) and PXD072589-diahs-cortex (20 cortex runs), because characteristics[cell line] admits no reserved word and cannot be filled for tissue rows.
- Organoid age: characteristics[age] (donor age) is 'not available'; days of differentiation are in characteristics[sampling time]. characteristics[material type] is omitted because 'organoid' is not in its fixed value list.
- IMR90-4 is the Cellosaurus synonym of IPS(IMR90)-4 (CVCL_C437) without a CLO/BTO/EFO term; validate-sdrf warns about it.
- Ancestry: Cellosaurus lists 'Population: Caucasian' for IMR-90 lineage only; no HANCESTRO value written.
