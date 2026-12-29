# nordic5_20261229_0940 — status

Accessions: `batches/nordic5_20261229_0940/accessions.txt`  
Branch: `nordic5_20261229_0940` (worktree `.claude/worktrees/nordic5_20261229_0940`)  
Re-audit: `python3 scripts/run_nordic_batch.py nordic5_20261229_0940`

## Status

Source: 2026-12-29 full audit `promote` queue, filtered by BigBio issue #8722 claims (7 of 13 candidates actively claimed by another annotator, 2 expired-but-his, 2 released after a failed channel-map search). Claimed PXD009554 and PXD042834.

| PXD / SDRF | Gate | Rounds | Rows | Notes |
|-----|------|--------|------|-------|
| PXD009554 | BLOCKED | 0 | 0 | Denmark; animals per group for the 12-week TMT experiment only in the paywalled JPR 2018 Methods; all open sources checked (see PXD009554.recheck.md); RELEASED on #8722 |
| PXD069055 | CONTRIBUTED | 3 | 18 | Sweden; carried over from nordic5_20261228_1643: narrowed to PD groups 1–6 (18 NP ECM runs blocked, matching sandbox #11901); fresh PASS (nordic5-20261229-r1); [#11977](https://github.com/bigbio/sdrf-annotated-datasets/pull/11977) force-updated |
| PXD042834 | BLOCKED | 0 | 0 | Denmark; no source maps S1–S12 to genotype/treatment (paper, BioStudies source data, DIA-NN output checked; see PXD042834.recheck.md); RELEASED on #8722 |

## Audit

_Refreshed 2026-12-29 08:40 UTC_

| PXD | action | severity | findings |
|-----|--------|----------|----------|
| PXD009554 | `promote` | minor | minor:multiplex_without_prep_batch |
| PXD042834 | `promote` | minor | minor:no_factors; minor:generic_source_names |
