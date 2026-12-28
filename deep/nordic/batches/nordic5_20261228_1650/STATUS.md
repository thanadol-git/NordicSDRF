# nordic5_20261228_1650 — status

Accessions: `batches/nordic5_20261228_1650/accessions.txt`  
Branch: `nordic5_20261228_1650` (worktree `.claude/worktrees/nordic5_20261228_1650`)  
Re-audit: `python3 scripts/run_nordic_batch.py nordic5_20261228_1650`

## Status

Source: `promote` queue from the 2026-12-28 full audit (BigBio sandbox drafts with no local blocker), run in parallel with annotate batch `nordic5_20261228_1643`. Each worker rechecks the sandbox draft and its BLOCKED/BRIEF note against the evidence and recommends promote to `datasets/` or keep in sandbox. One worker per PXD.

| PXD / SDRF | Gate | Rounds | Rows | Notes |
|-----|------|--------|------|-------|
| PXD020812 | REVIEW_PENDING | 0 | 338 | Denmark; main file 248 rows (in vivo SILAC epiWAT; digits 1-8 are high-pH fractions, not mice: one source per genotype) + IP file 90 rows (anti-MDM2 vs IgG, 3 antibody experiments); 22 MORC2 IP runs blocked (no deposited search); review running |
| PXD036832 | REVIEW_PENDING | 3 | 159 | Sweden; round-3 FAIL → rows 1-143 female + age 9W (time-course cohort 180805, all female), 11 run-sheet conflicts set unresolved; round-4 review running |
| PXD045141 | BLOCKED | 0 | 0 | Norway; keep in sandbox: LC-MS_files.7z is truncated (548 MB of ~67.3 GB per its 7z header), and no run-to-donor/time-point map explains the 13 runs (paper: 5 donors × 2 time points); see annotations/PXD045141.BLOCKED.md |
| PXD045452 | REVIEW_PENDING | 0 | 87 | Denmark; specimen rows now name the deposited .mgf (specimen .d folders hold no analysis.baf); BigBio CI treats peak lists as advisory (precedent PXD047091); 14 runs blocked; independent review running |
| PXD063928 | REVIEW_PENDING | 0 | 9 | Denmark; 9 DIA co-IP runs (modifications decoded from deposited Spectronaut .sne); 6 TAILS TMTpro runs stay blocked (no cited channel map); review running |

## Audit

_Refreshed 2026-12-28 19:33 UTC_

| PXD | action | severity | findings |
|-----|--------|----------|----------|
| PXD020812 | `fix` | major | info:biolrep_all_ones; major:review_missing; major:review_missing |
| PXD036832 | `fix` | major | major:review_missing |
| PXD045141 | `promote` | minor | minor:generic_source_names |
| PXD045452 | `fix` | major | major:review_missing |
| PXD063928 | `fix` | major | major:review_missing |
