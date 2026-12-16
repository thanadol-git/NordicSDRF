# review_pilot1 — status

Accessions: `batches/review_pilot1/accessions.txt`  
Branch: `deep/nordic/review_pilot1`  
Re-audit: `python3 scripts/run_nordic_batch.py review_pilot1`

## Status

| PXD / file | Gate | Rounds | Rows | Key repairs |
|------------|------|--------|------|-------------|
| PXD013062 | APPROVED | 2 | 21 | Added growth condition (3D tumorsphere, PromoCell XF) + sample material (ECM-enriched extract); precursor tolerance `not available` |
| PXD017542 | APPROVED | 2 | 72 | EV recorded (`cellular component`), biological replicate 1 per lettered sample (no donor info), spike-in `CT=mixture`, MS2 scan range |
| PXD015289 | APPROVED | 4 | 306 | Treatment status per paper ('collected prior to treatment'); pooled-urine technical replicates 1-6 per fraction; per-patient Gleason/stage/PSA/RCC subtype from Suppl. Table 1; biological replicate 1..n per condition; clinical + oncology templates |
| PXD014155 (HeLa) | APPROVED | 2 (re-annotated) | 30 | Re-annotated from scratch: fixed Met/Promega mislabel; 15 sources (prep x time), duplicate digestions as technical replicates; link to paper confirmed via PXD008193 (same raw files) |
| PXD014155-proteinmix | APPROVED | 1 (re-annotated) | 16 | Re-annotated: protein-mix composition, 8 duplicate pairs inferred from file numbering, ms-proteomics only |
| PXD004358 | APPROVED | 5 | 38 | Cell line `GM23363`; dimethyl labels Fixed per channel; `enrichment process` (glycopeptide enrichment / flow-through not applicable) |

Lessons: earlier "reviewed" files all failed fresh review — missing sample-material context (ECM, EV, enrichment), unsupported biological-replicate numbering, and unchecked paper links were the recurring defects. `convert-openms` cannot parse iTRAQ (case) or dimethyl labels (unsupported) — converter limitations, not SDRF errors.

## Audit

_Refreshed 2026-12-15 15:04 UTC_

| PXD | action | severity | findings |
|-----|--------|----------|----------|
| PXD004358 | `review` | major | major:review_missing |
| PXD013062 | `review` | major | major:review_missing |
| PXD014155 | `review` | major | info:biolrep_all_ones; major:review_missing; major:review_missing |
| PXD015289 | `review` | major | major:review_missing |
| PXD017542 | `review` | major | major:review_missing |
