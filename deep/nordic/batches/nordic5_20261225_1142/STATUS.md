# nordic5_20261225_1142 — status

Accessions: `batches/nordic5_20261225_1142/accessions.txt`  
Branch: `nordic5_20261225_1142` (worktree `.claude/worktrees/nordic5_20261225_1142`)  
Re-audit: `python3 scripts/run_nordic_batch.py nordic5_20261225_1142`

## Status

Source: refreshed Nordic `annotate` queue (2026-12-25), first five PXDs absent from BigBio upstream `main` (datasets/ and sandbox/) with no open BigBio PR. One worker agent per PXD in parallel; each SDRF passed a fresh-context `sdrf-adversarial-review` with approval recorded in the review gate.

| PXD | Gate | Rounds | Rows | Notes |
|-----|------|--------|------|-------|
| PXD005914 | APPROVED | 3 | 510 | Edfors 2018 TMT10, 9 cell lines x 3 sets; per-set reference pool sources (a single pool source fails `structure` because sets share fraction numbers; Supplementary Data 9 reports POOL_r1-r3), biological replicate 1/2/3; BJ age <1M; Q Exactive HF from headers |
| PXD009521 | APPROVED | 3 | 99 | Ezzat 2019 RSV / particle protein corona in human, macaque and bovine fluids; each separate incubation its own source (biological replicate 1-3), injections technical; NH2/COOH particle and diluted-plasma arms not in the paper, fluid attributes `not available` |
| PXD009651 | APPROVED | 1 | 800 | Arabidopsis TMT10plex, 5 genotypes x 2 biological replicates, HiRIEF 72 fractions; `b` files as technical replicate 2; ms-proteomics + plants (clinical-metadata dropped) |
| PXD005508 | BLOCKED | — | 1930 | Thermal proteome profiling: TMT channel -> temperature map not sourced for any of the 16 sets; SDRF kept, not reviewed; see `annotations/PXD005508.BLOCKED.md` |
| PXD010230 | BLOCKED | — | 18 | 18O-labelled CSF: diagnosis (AD / DLB / SCI) per patient not deposited, paper closed; sample2/sample3 RAW byte-identical; SDRF kept, not reviewed; see `annotations/PXD010230.BLOCKED.md` |


## Audit

_Refreshed 2026-12-26 10:17 UTC_

| PXD | action | severity | findings |
|-----|--------|----------|----------|
| PXD005508 | `review` | major | major:review_missing |
| PXD005914 | `promote` | info | info:review_approved |
| PXD009521 | `promote` | info | info:review_approved |
| PXD009651 | `promote` | info | info:review_approved |
| PXD010230 | `review` | major | minor:no_factors; major:review_missing |
