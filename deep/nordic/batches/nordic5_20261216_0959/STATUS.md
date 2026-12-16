# nordic5_20261216_0959 — status

Accessions: `batches/nordic5_20261216_0959/accessions.txt`  
Branch: `deep/nordic/nordic5_20261216_0959`  
Re-audit: `python3 scripts/run_nordic_batch.py nordic5_20261216_0959`

## Status

| PXD | Gate | Rounds | Rows | Notes |
|-----|------|--------|------|-------|
| PXD025431 | APPROVED | 2 | 33 | DIA value bare form; biological replicate 1..10 per lesional group (paired AD biopsies keep one number); acquisition date `not available` (file prefix = queue date); iRT spike-in |
| PXD036796 | APPROVED | 1 | 54 | Manifest locations expanded; SDRF unchanged |
| PXD048461 | APPROVED | 2 | 22 | Biological replicate per sex group; `tooth` for 5 extracts without enamel proteins (Table S7); reagents `not applicable`; mammoth disease `not available` |
| PXD052229 | BLOCKED | 0 | 144 | No run → pig / infection group / trachea map anywhere reachable; see `annotations/PXD052229.BLOCKED.md` |
| PXD026644 | BLOCKED | 0 | 70 | No sample group labels; ID ranges hint OOM/Rochester but unstated; see `annotations/PXD026644.BLOCKED.md` |


## Audit

_Refreshed 2026-12-16 08:59 UTC_

| PXD | action | severity | findings |
|-----|--------|----------|----------|
| PXD025431 | `review` | major | major:review_missing |
| PXD026644 | `review` | major | minor:no_factors; major:review_missing |
| PXD036796 | `review` | major | major:review_missing |
| PXD048461 | `review` | major | info:biolrep_all_ones; major:review_missing |
| PXD052229 | `review` | major | minor:no_factors; major:review_missing |
