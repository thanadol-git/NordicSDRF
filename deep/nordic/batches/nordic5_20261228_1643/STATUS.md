# nordic5_20261228_1643 — status

Accessions: `batches/nordic5_20261228_1643/accessions.txt`  
Branch: `nordic5_20261228_1643` (worktree `.claude/worktrees/nordic5_20261228_1643`)  
Re-audit: `python3 scripts/run_nordic_batch.py nordic5_20261228_1643`

## Status

Source: refreshed Nordic `annotate` queue (full audit 2026-12-28 vs BigBio `main` 2aa04784). PXD068580 dropped: published to BigBio `datasets/` (#11557, merged 2026-12-28 15:33). PXD052232 rechecked: earlier local report blocked on an unpublished mixed-run design. One worker agent per PXD in parallel.

| PXD / SDRF | Gate | Rounds | Rows | Notes |
|-----|------|--------|------|-------|
| PXD052232 | ANNOTATING | 0 | 0 | Denmark; recheck of earlier blocker |
| PXD054352 | ANNOTATING | 0 | 0 | Denmark |
| PXD057901 | REVIEW_PENDING | 0 | 512 | Denmark; 4 siblings (chx, parkin, tak243 SILAC × 12 fractions; prm) cover all 178 RAW; no paper — values from PRIDE protocols, mqpar, Skyline, RAW names/headers; independent review running |
| PXD069055 | REVIEW_PENDING | 0 | 36 | Sweden; nanoparticle protein coronas from RA/OA synovial fluid (12 groups × 3 injections); all 36 RAW mapped from header sample names + PD export; independent review running |

## Audit

_Refreshed 2026-12-28 19:17 UTC_

| PXD | action | severity | findings |
|-----|--------|----------|----------|
| PXD052232 | `annotate` | info | — |
| PXD054352 | `fix` | major | major:dia_nt_ac_with_dia_template; major:review_missing |
| PXD057901 | `review` | major | major:review_missing; major:review_missing; major:review_missing; major:review_missing |
| PXD069055 | `review` | major | info:biolrep_all_ones; major:review_missing |
