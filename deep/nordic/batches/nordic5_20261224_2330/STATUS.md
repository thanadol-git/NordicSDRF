# nordic5_20261224_2330 — status

Accessions: `batches/nordic5_20261224_2330/accessions.txt`  
Branch: `nordic5_20261224_2330` (worktree `.claude/worktrees/nordic5_20261224_2330`)  
Re-audit: `python3 scripts/run_nordic_batch.py nordic5_20261224_2330`

## Status

Source: Nordic `annotate` queue (2026-12-24), next five PXDs without local files. One worker agent per PXD in parallel; each SDRF goes to a fresh-context `sdrf-adversarial-review`.

| PXD / SDRF | Gate | Rounds | Rows | Notes |
|-----|------|--------|------|-------|
| PXD003190 | APPROVED | 1 | 25 | Welker 2016 PNAS collagen reference database, 25 species x 1 specimen; Dama dama file listed by PRIDE as Alces alces (pepXML confirms Dama); organism part `not available` (Dataset S2 behind bot check) |
| PXD003102 / PXD003102-scx | REVIEW PENDING | — | 33 / 12 | Archaeon growth stages; same raw files as PXD004179 (batch nordic5_20261225_0006); committed in a follow-up once approved |

Dropped (already in BigBio `datasets/` from upstream bulk PRs, workers stopped, files not committed): PXD002236, PXD002446, PXD003074.


## Audit

_Refreshed 2026-12-24 23:18 UTC_

| PXD | action | severity | findings |
|-----|--------|----------|----------|
| PXD002236 | `review` | major | major:review_missing |
| PXD002446 | `review` | major | major:review_missing |
| PXD003074 | `review` | major | major:review_missing; major:review_missing; major:review_missing |
| PXD003102 | `review` | major | major:review_missing; major:review_missing |
| PXD003190 | `promote` | info | info:biolrep_all_ones; info:review_approved |
