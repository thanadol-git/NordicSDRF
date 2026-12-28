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
| PXD057901 | CONTRIBUTED (3/4) | 1 | 512 | Denmark; chx, parkin, tak243 independent PASS → [#11974](https://github.com/bigbio/sdrf-annotated-datasets/pull/11974) `datasets/`; prm FAIL (heavy label mods, sample role column, per-run light standard) → repair running |
| PXD069055 | REVIEW_PENDING | 1 | 36 | Sweden; round-1 FAIL: RA donor info omitted → RA rows pooled/adult from OAC 2022 full text (5 RA patients 4f/1m, 65-80 y, pooled); round-2 review running |

## Audit

_Refreshed 2026-12-28 19:31 UTC_

| PXD | action | severity | findings |
|-----|--------|----------|----------|
| PXD052232 | `review` | major | major:review_missing; major:review_missing |
| PXD054352 | `review` | major | info:biolrep_all_ones; major:review_missing; major:review_missing; major:review_missing |
| PXD057901 | `review` | major | info:review_approved; info:review_approved; major:review_missing; info:review_approved |
| PXD069055 | `review` | major | info:biolrep_all_ones; major:review_missing |
