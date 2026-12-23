# nordic5_20261222_2204 — status

Accessions: `batches/nordic5_20261222_2204/accessions.txt`  
Branch: `nordic5_20261222_2204`  
Audit before / after: `audit_before.tsv`, `audit_after.tsv` (`sdrf-tools audit-corpus` against the bigbio main snapshot)

## Status

Source: Nordic deep-fix queue (batch 4); one worker agent per PXD in parallel, each SDRF passed a fresh-context independent review (`sdrf-adversarial-review`), approval recorded in the review gate.

| PXD / SDRF | Gate | Review rounds | Rows | Notes |
|-----|------|--------|------|-------|
| PXD062859-phospho | APPROVED | 2 | 120 | T-47D WT vs FGFR2 KO x FGF ligands x 40 min/72 h; TiO2 two-step elution as fractions 1/2 (CHMO:0002305, no PRIDE:0000550 child fits); Exploris 480 from all RAW headers (PRIDE says Q Exactive HF) |
| PXD062859-proteome | APPROVED | 2 | 60 | New split: proteome aliquot of the same 60 lysates; modifications from summary.txt PRO search (no Phospho/pyro-Glu); replaces fake fraction 3 |
| PXD064353 | APPROVED | 2 | 36 | Muscle biopsies of 18 men pre/post 10 wk resistance training; `sampling time` 0/10 week mirrors factor; biological replicate per subject; placebo/fexofenadine arm not deposited (not available, limitation); dia-acquisition template |
| PXD064627-phospho | APPROVED | 1 | 71 | HL-60 and neutrophil-like cells, DEX/PRED time courses, Ti-IMAC; compound/exposure duration mirror factors; clinical-metadata + dia-acquisition |
| PXD064627-proteome | APPROVED | 1 | 72 | New split: single-shot proteome of the same digests (removes 71 duplicate coordinates) |
| PXD064627-neutrophil | APPROVED | 1 | 20 | New split: buffy-coat neutrophils, fresh/DMSO/DEX/PRED x 5; donor identity not reported |
| PXD066160 | APPROVED | 2 | 338 | De novo protein sequencing protease panel; `characteristics[protease]` mirrors factor; sample identities (mAb1-3, PA = 5-mAb pool, Nb1-10, miBd1-3) from Zenodo/InstaNexus; elastase = leukocyte elastase MS:1001915; ms-proteomics only (purified proteins) |
| PXD069977 | APPROVED | 2 | 93 | P. thermoglucosidasius DSM 2542 WT + 4 sporulation knockouts x time; genotype factor mirrors characteristic; flasks as biological replicates 1-3 (authors call them technical); HCD 40 NCE from RAW |

Removed (replaced by splits): `PXD062859.sdrf.tsv`, `PXD064627.sdrf.tsv` and their manifests/reports.

## Audit after

All five PXDs: action `promote`, severity `info` (only `review_approved`; PXD066160 also `biolrep_all_ones`, justified in its manifest: one digest per protein x protease x condition).

## Known tool false positives (recorded in manifests)

- `sdrf-tools check`: Gln->pyro-Glu (UNIMOD:28), Met-loss (UNIMOD:765/766), CHMO:0002305 (PRIDE-only index).
- `reconcile`: instrument (RAW headers override PRIDE) and cleavage agent (PRIDE digest field lists 4 of 12 enzymes) for PXD062859/PXD066160.
- `convert-openms`: aborts on `not available` / `not applicable` precursor tolerance (PXD064353, PXD064627, PXD066160 de novo rows).

## Open items

- PXD064353: placebo vs fexofenadine allocation per subject not deposited; add treatment factor if the authors publish it.
- PXD062859: FGF1/FGF3/FGF10 inferred from F1/F3/F10 file tags (paper names only FGF7); cell line spelled `T47D` (Cellosaurus `T-47D`).
- PXD066160: 108 numbered BSA optimisation runs have no deposited run-to-condition map; PB/AC/Dec-2024 samples unidentified.
- PXD069977: flask order R1-R3 within a triplet follows file-ID order (not independently confirmable).
