# nordic5_20261229_1700 — status

Accessions: `batches/nordic5_20261229_1700/accessions.txt`  
Branch: `deep/nordic/nordic5_20261229_1700`  
Re-audit: `python3 scripts/run_nordic_batch.py nordic5_20261229_1700`

## Status

Step-4 judgement-call inspect batch 2 (updates of published `datasets/` SDRFs). All five claimed on #8722.

| PXD | Outcome | BigBio |
|-----|---------|--------|
| PXD015859 | Real defect: technical replicate varied within one TMT RAW. Repaired; independent review PASS | update PR [#13202](https://github.com/bigbio/sdrf-annotated-datasets/pull/13202) |
| PXD001404 | Real defect: duplicate row coordinates. Repaired; review PASS | update PR [#13212](https://github.com/bigbio/sdrf-annotated-datasets/pull/13212) |
| PXD013923 | Real defect: 21 duplicate coordinates, one source per SILAC channel; super-SILAC channel biological replicate `pooled` (round 2). Review PASS | update PR [#13278](https://github.com/bigbio/sdrf-annotated-datasets/pull/13278) |
| PXD017783 | False positive (`biolrep_collapsed_within_factor`); left as published | released on #8722 |
| PXD001907 | False positive (`biolrep_collapsed_within_factor`); left as published | released on #8722 |

Notes: `biolrep_collapsed_within_factor` was wrong on 3 of 4 flags so far (single-lysate, benchmark and cell-line designs); a refinement of that audit rule is a candidate. Recheck notes: `PXD017783.recheck.md`, `PXD001907.recheck.md`.

## Audit

_Refreshed 2026-12-29 16:00 UTC_

| PXD | action | severity | findings |
|-----|--------|----------|----------|
| PXD001404 | `inspect` | major | minor:no_factors; major:duplicate_row_coordinate |
| PXD001907 | `inspect` | major | info:biolrep_all_ones; major:biolrep_collapsed_within_factor; minor:factor_without_matching_column |
| PXD015859 | `inspect` | major | major:techrep_varies_within_file; minor:fractionation_unspecified; minor:multiplex_without_prep_batch; minor:factor_without_matching_column |
| PXD013923 | `inspect` | major | info:biolrep_all_ones; major:duplicate_row_coordinate; major:biolrep_collapsed_within_factor; minor:multiplex_without_prep_batch |
| PXD017783 | `inspect` | major | info:biolrep_all_ones; major:biolrep_collapsed_within_factor |
