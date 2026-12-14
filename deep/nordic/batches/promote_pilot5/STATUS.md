# Promote pilot 5 — status

Accessions: `batches/promote_pilot5/accessions.txt`  
Branch: `deep/nordic/promote_pilot5`  
Re-audit: `python3 scripts/run_nordic_batch.py promote_pilot5`

## Status

| PXD | Gate | BigBio PR | PR state |
|-----|------|-----------|----------|
| PXD038135 | APPROVED | [#7261](https://github.com/bigbio/sdrf-annotated-datasets/pull/7261) | OPEN |
| PXD024346 | APPROVED | [#7262](https://github.com/bigbio/sdrf-annotated-datasets/pull/7262) | OPEN |
| PXD052904 | APPROVED | [#7263](https://github.com/bigbio/sdrf-annotated-datasets/pull/7263) | OPEN |
| PXD016918 | APPROVED | [#7264](https://github.com/bigbio/sdrf-annotated-datasets/pull/7264) | OPEN |
| PXD009519 | APPROVED | [#7265](https://github.com/bigbio/sdrf-annotated-datasets/pull/7265) | OPEN |

Deterministic validation (structure / check / parse_sdrf) passed for all five before contribute.

Sandbox leftovers: PXD016918 / PXD009519 still have upstream sandbox copies; clean after merge if reviewers want.

## Logs

Per-PXD deep / revalidate logs live in `logs/`. Batch re-audits append `logs/reaudit_*.log`.

## Audit

_Refreshed 2026-12-14 21:50 UTC_

| PXD | action | severity | findings |
|-----|--------|----------|----------|
| PXD038135 | `promote` | info | — |
| PXD024346 | `promote` | info | info:biolrep_all_ones |
| PXD052904 | `promote` | info | — |
| PXD016918 | `promote` | info | — |
| PXD009519 | `promote` | info | info:biolrep_all_ones |
