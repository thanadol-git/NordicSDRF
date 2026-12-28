# nordic5_20261228_1435 — status

Accessions: `batches/nordic5_20261228_1435/accessions.txt`  
Branch: `nordic5_20261227_continue` (worktree `.claude/worktrees/nordic5_20261227_2005`)  
Previous batch: `nordic5_20261227_2205` has PXD027331 repaired; campaign stopped during independent re-review.

## Status

Source: refreshed Nordic unpublished queue after `nordic5_20261227_2205`. Next five PXDs absent from BigBio upstream `main` (`datasets/` and `sandbox/`) with no BigBio PR. Skipped PXD036832 (now sandbox), PXD038929 (open sandbox PR 11249), and PXD052232 (local BLOCKED report: mixed-run design unpublished). PRIDE country confirmed on the project record. One worker agent per PXD in parallel.

| PXD / SDRF | Gate | Rounds | Rows | Notes |
|-----|------|--------|------|-------|
| PXD039681-peptides | CONTRIBUTED | 3 | 6 | Sweden; round-2 FAIL on Sigma insulin chain B labelled synthetic → not synthetic / not applicable; round-3 PASS (nordic5-20261228-r3); added to [#11773](https://github.com/bigbio/sdrf-annotated-datasets/pull/11773) |
| PXD039681-muc5b | CONTRIBUTED | 2 | 2 | Sweden; round-2 PASS (nordic5-20261228-r2): Oxidation (M) → not available, MdpL row adds unspecific cleavage; [#11773](https://github.com/bigbio/sdrf-annotated-datasets/pull/11773) `datasets/` |
| PXD044934 | REVIEW_PENDING | 0 | 66 | Denmark; 9 sibling SDRFs (gluc-dda, gluc-prm, hela-qc, herceptin, immunopeptidomics, nanobodies, sbrodae, snake-venoms, wound-fluids) cover 66/67 RAW; Herceptin elastase RAW blocked (enzyme unidentifiable); independent reviews running |
| PXD046954-etanercept-ctrl | CONTRIBUTED | 2 | 1 | Sweden; round-1 FAIL on data file (0-byte zip member) → repaired to `Etanercept_Ctrl.zip`; round-2 PASS (nordic5-20261228-r2); [#11766](https://github.com/bigbio/sdrf-annotated-datasets/pull/11766) `datasets/` |
| PXD046954 remaining RAW | BLOCKED | 0 | 8 | Sweden; MdpS has no PSI-MS cleavage term; autoproteolysis is MS1-only; localization RAW files not deposited |
| PXD052553 | BLOCKED | 0 | 0 | Sweden; TMT-10plex F11/F12 channel map recovered from PD export, but no source links those plexes to Exp3_1/Exp3_2 RAW sets; no SDRF built |
| PXD053083-dda-interactome | CONTRIBUTED | 1 | 16 | Denmark; `ambra1 genotype` column lowercased; independent PASS (nordic5-20261228-r1); [#11762](https://github.com/bigbio/sdrf-annotated-datasets/pull/11762) `datasets/` |
| PXD053083-dda-ph | CONTRIBUTED | 1 | 16 | Denmark; independent PASS (nordic5-20261228-r1); `ph` token kept opaque; [#11762](https://github.com/bigbio/sdrf-annotated-datasets/pull/11762) |
| PXD053083-dia-ip | CONTRIBUTED | 1 | 16 | Denmark; re-reviewed after column rename, PASS (nordic5-20261228-r1); [#11762](https://github.com/bigbio/sdrf-annotated-datasets/pull/11762) |

## Audit

_Refreshed 2026-12-28 15:17 UTC_

| PXD | action | severity | findings |
|-----|--------|----------|----------|
| PXD039681 | `review` | major | info:biolrep_all_ones; info:review_approved; major:review_missing |
| PXD044934 | `review` | major | info:biolrep_all_ones; info:biolrep_all_ones; major:review_missing; major:review_missing |
| PXD046954 | `promote` | info | info:review_approved |
| PXD052553 | `inspect` | info | — |
| PXD053083 | `promote` | info | info:review_approved; info:review_approved; info:review_approved |
