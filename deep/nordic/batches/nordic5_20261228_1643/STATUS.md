# nordic5_20261228_1643 — status

Accessions: `batches/nordic5_20261228_1643/accessions.txt`  
Branch: `nordic5_20261228_1643` (worktree `.claude/worktrees/nordic5_20261228_1643`)  
Re-audit: `python3 scripts/run_nordic_batch.py nordic5_20261228_1643`

## Status

Source: refreshed Nordic `annotate` queue (full audit 2026-12-28 vs BigBio `main` 2aa04784). PXD068580 dropped: published to BigBio `datasets/` (#11557, merged 2026-12-28 15:33). PXD052232 rechecked: earlier local report blocked on an unpublished mixed-run design. One worker agent per PXD in parallel.

| PXD / SDRF | Gate | Rounds | Rows | Notes |
|-----|------|--------|------|-------|
| PXD052232 | REVIEW_PENDING | 0 | 16 | Denmark; earlier block lifted: run maps found in deposited .pdResult (yaim S1-S10) and sister deposit PXD045801 .msf (dn8); 2 TMT runs stay blocked (no channel map); review running |
| PXD054352 | REVIEW_PENDING | 0 | 1076 | Denmark; 8 siblings (sections, qc-cell-lines, single-fibers, myoblast-differentiation, tissue-gpf, tissue-coip, c2c12-coip, shsy5y-coip) from Eapen, Schmidt et al. 2026 Commun Biol; 140 runs blocked (blanks, tests, contradicted/unpublished/ambiguous series); review running |
| PXD057901 | CONTRIBUTED (3/4) | 1 | 512 | Denmark; chx, parkin, tak243 independent PASS → [#11974](https://github.com/bigbio/sdrf-annotated-datasets/pull/11974) `datasets/`; prm FAIL (heavy label mods, sample role column, per-run light standard) → repair running |
| PXD069055 | CONTRIBUTED | 2 | 36 | Sweden; round-2 PASS (nordic5-20261228-r2) after RA pooling fix; [#11977](https://github.com/bigbio/sdrf-annotated-datasets/pull/11977) `datasets/` |

## Audit

_Refreshed 2026-12-28 19:33 UTC_

| PXD | action | severity | findings |
|-----|--------|----------|----------|
| PXD052232 | `review` | major | major:review_missing; major:review_missing |
| PXD054352 | `review` | major | info:biolrep_all_ones; major:review_missing; major:review_missing; major:review_missing |
| PXD057901 | `review` | major | info:review_approved; info:review_approved; major:review_missing; info:review_approved |
| PXD069055 | `promote` | info | info:biolrep_all_ones; info:review_approved |
