# nordic5_20261225_1800 — status

Accessions: `batches/nordic5_20261225_1800/accessions.txt`  
Branch: `nordic5_20261225_1800` (worktree `.claude/worktrees/nordic5_20261225_1800`)  
Re-audit: `python3 scripts/run_nordic_batch.py nordic5_20261225_1800`

## Status

Source: refreshed Nordic `annotate` queue, next five PXDs absent from BigBio upstream `main` (datasets/ and sandbox/) with no open BigBio PR (checked 2026-12-25 18:00). One worker agent per PXD in parallel; each SDRF passed a fresh-context `sdrf-adversarial-review` with approval recorded in the review gate.

| PXD | Gate | Rounds | Rows | Notes |
|-----|------|--------|------|-------|
| PXD014440 | APPROVED | 1 | 48 | Mouse microglia and neurons (MACS) from 12 mice, WT vs tmTNF delta/delta; `…2.raw` re-injections technical replicate 2; Q Exactive HF Top10 NCE 27 from headers; genotype column per PXD047019 precedent |
| PXD015220 | APPROVED | 1 | 50 | Experimental gingivitis saliva, 10 volunteers x 5 days (sampling time factor); biological replicate 1-10 tracks the volunteer; `individual` not available (no volunteer map); Orbitrap Fusion from headers (PRIDE's LCQ Classic dropped) |
| PXD015872 | APPROVED | 1 | 72 | THP-1 triplex dimethyl (A light / B medium / C heavy, constant across R1-R4 per pdResult), 6 SCX fractions; per-channel fixed dimethyl from the .msf |
| PXD014038 | BLOCKED | — | 24 | Zika / congenital Zika syndrome infant ocular surface: membrane -> infant map (ACS SI Table S7) behind a bot check; RAW codes give 10 infants vs 8 in the paper; coded infant IDs, no initials; see `annotations/PXD014038.BLOCKED.md` |
| PXD016005 | BLOCKED | — | 360 | U2OS TMT: channel -> treatment (control siRNA / siRNA-eIF4A3 / ActD) map in Science SI behind a bot check; see `annotations/PXD016005.BLOCKED.md` |


## Audit

_Refreshed 2026-12-26 10:56 UTC_

| PXD | action | severity | findings |
|-----|--------|----------|----------|
| PXD014038 | `review` | major | major:review_missing |
| PXD014440 | `promote` | info | info:review_approved |
| PXD015220 | `promote` | info | info:review_approved |
| PXD015872 | `promote` | info | info:review_approved |
| PXD016005 | `review` | major | minor:no_factors; major:review_missing |
