# nordic5_20261221_1124 — status

Accessions: `batches/nordic5_20261221_1124/accessions.txt`  
Branch: `deep/nordic/nordic5_20261221_1124`  
Re-audit: `python3 scripts/run_nordic_batch.py nordic5_20261221_1124`

## Status

Source: refreshed audit `fix` queue (2026-12-21), first five actionable PXDs; one worker agent per PXD in parallel.

| PXD / SDRF | Gate | Rounds | Rows | Notes |
|-----|------|--------|------|-------|
| PXD009295 | APPROVED | 2 | 41 | Antibody standard vs trastuzumab x 4 proteases, dimethyl light/medium; sample material factor; technical replicates per source/label; HCD from 40 RAW headers; pyro-Glu PP=Any N-term |
| PXD009383 | APPROVED | 1 | 248 | Lung tumour early vs late recurrence, iTRAQ4 x 10 plexes; preparation batch = plex; biological replicate per phenotype; alkylation IAA; Table S1 from supplement |
| PXD011677 | APPROVED | 1 | 109 | HeLa protease-ratio series + phosphoproteome (8 runs newly annotated); split from one file into 4; comment[sample preparation method] / protease ratio mirror the factors |
| PXD011677-raw264 | APPROVED | 2 | 22 | RAW 264.7 LPS secretome (FASP/in-solution/PAC/TFE) + base proteome; biological replicate 1-3 for the base-proteome samples |
| PXD011677-muscle | APPROVED | 1 | 6 | Mouse gastrocnemius FASP vs PAC, one extract, 3 aliquots each |
| PXD011677-silac | APPROVED | 1 | 78 | New: U2OS GFP-TTP SILAC pulldowns (26 RAW); channel map from Supp Fig 3A (light ctrl, medium dox, heavy dox+IL-1b) |
| PXD015078-ftsh | APPROVED | 1 | 24 | Arabidopsis gun1 x lincomycin FtsH bands as SDS PAGE fractions of 4 total-extract sources; enrichment not applicable |
| PXD015078-supernatant | APPROVED | 1 | 12 | Soluble fraction, 2 genotypes x 2 treatments x 3 replicates; v2.0.0, untreated, seedling stage |
| PXD018744 | APPROVED | 1 | 62 | T-ALL PDX DIA proteome (31 mice x 2 injections); split from phospho; treatment characteristic mirrors factor; Exploris 480 from RAW headers; 219 TMT runs excluded (no channel map) |
| PXD018744-phospho | APPROVED | 1 | 31 | New split: DIA phosphoproteome of the same 31 mice |

## Audit

_Refreshed 2026-12-21 10:24 UTC_

| PXD | action | severity | findings |
|-----|--------|----------|----------|
| PXD009295 | `fix` | major | info:biolrep_all_ones; major:review_missing |
| PXD009383 | `fix` | major | minor:multiplex_without_prep_batch; major:review_missing |
| PXD011677 | `fix` | major | major:factor_without_matching_column; major:review_missing |
| PXD015078 | `fix` | major | info:biolrep_all_ones; major:characteristic_varies_without_factor; info:review_approved; info:review_approved |
| PXD018744 | `fix` | major | major:duplicate_row_coordinate; major:characteristic_varies_without_factor; major:factor_without_matching_column; major:review_missing |
