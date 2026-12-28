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
| PXD057901 | ANNOTATING | 0 | 0 | Denmark |
| PXD069055 | ANNOTATING | 0 | 0 | Sweden |

## Audit

_Refreshed 2026-12-28 15:43 UTC_

| PXD | action | severity | findings |
|-----|--------|----------|----------|
| PXD052232 | `annotate` | info | — |
| PXD054352 | `annotate` | info | — |
| PXD057901 | `annotate` | info | — |
| PXD068580 | `annotate` | info | — |
| PXD069055 | `annotate` | info | — |
