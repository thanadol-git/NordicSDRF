# nordic5_20261228_1650 — status

Accessions: `batches/nordic5_20261228_1650/accessions.txt`  
Branch: `nordic5_20261228_1650` (worktree `.claude/worktrees/nordic5_20261228_1650`)  
Re-audit: `python3 scripts/run_nordic_batch.py nordic5_20261228_1650`

## Status

Source: `promote` queue from the 2026-12-28 full audit (BigBio sandbox drafts with no local blocker), run in parallel with annotate batch `nordic5_20261228_1643`. Each worker rechecks the sandbox draft and its BLOCKED/BRIEF note against the evidence and recommends promote to `datasets/` or keep in sandbox. One worker per PXD.

| PXD / SDRF | Gate | Rounds | Rows | Notes |
|-----|------|--------|------|-------|
| PXD020812 | CONTRIBUTED | 1 | 338 | Denmark; both files independent PASS (nordic5-20261228-r1); 22 MORC2 runs blocked; claimed in #8722; [#12549](https://github.com/bigbio/sdrf-annotated-datasets/pull/12549) `datasets/` |
| PXD036832 | CONTRIBUTED | 3 | 159 | Sweden; round-3 FAIL → rows 1-143 female + age 9W (time-course cohort 180805, all female), 11 run-sheet conflicts set unresolved; claimed in #8722; round-4 PASS; [#12552](https://github.com/bigbio/sdrf-annotated-datasets/pull/12552) `datasets/` |
| PXD045141 | BLOCKED | 0 | 0 | Norway; keep in sandbox: LC-MS_files.7z is truncated (548 MB of ~67.3 GB per its 7z header), and no run-to-donor/time-point map explains the 13 runs (paper: 5 donors × 2 time points); see annotations/PXD045141.BLOCKED.md |
| PXD045452 | CONTRIBUTED | 1 | 87 | Denmark; independent PASS (nordic5-20261228-r1); .mgf peak-list data files accepted (BigBio CI advisory; precedent PXD047091); 14 runs blocked; claimed in #8722; [#12550](https://github.com/bigbio/sdrf-annotated-datasets/pull/12550) `datasets/` |
| PXD063928 | CONTRIBUTED | 1 | 9 | Denmark; round-1 FAIL: co-IP not encoded → characteristics[enrichment process] = sample enrichment; ; 6 TAILS runs blocked; claimed in #8722; round-2 PASS; [#12551](https://github.com/bigbio/sdrf-annotated-datasets/pull/12551) `datasets/` |

## Audit

_Refreshed 2026-12-28 19:33 UTC_

| PXD | action | severity | findings |
|-----|--------|----------|----------|
| PXD020812 | `fix` | major | info:biolrep_all_ones; major:review_missing; major:review_missing |
| PXD036832 | `fix` | major | major:review_missing |
| PXD045141 | `promote` | minor | minor:generic_source_names |
| PXD045452 | `fix` | major | major:review_missing |
| PXD063928 | `fix` | major | major:review_missing |
