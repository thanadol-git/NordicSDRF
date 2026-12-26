# nordic5_20261225_1750 — status

Accessions: `batches/nordic5_20261225_1750/accessions.txt`  
Branch: `nordic5_20261225_1750` (worktree `.claude/worktrees/nordic5_20261225_1750`)  
Re-audit: `python3 scripts/run_nordic_batch.py nordic5_20261225_1750`

## Status

Source: refreshed Nordic `annotate` queue, first five PXDs absent from BigBio upstream `main` (datasets/ and sandbox/) with no open BigBio PR (checked 2026-12-25 17:50). One worker agent per PXD in parallel; each SDRF passed a fresh-context `sdrf-adversarial-review` with approval recorded in the review gate.

| PXD / SDRF | Gate | Rounds | Rows | Notes |
|-----|------|--------|------|-------|
| PXD010288 | APPROVED | 1 | 394 | HeLa SEC-SWATH, interphase vs mitosis, biological replicates 1-3; dia-acquisition; 2 runs (I161105_130, _134) absent from every sample table and left out |
| PXD010288-dda | APPROVED | 2 | 183 | DDA library runs; I170124_002/_003 have authors' fraction numbers -3/-1 (sdrf-skills `build.py` patched to accept any integer); audit `non_integer_fraction` ruled a false positive by the reviewer (no FAIMS, TripleTOF 6600) |
| PXD010817 | APPROVED | 2 | 404 | Oomycete PM vs DRM iTRAQ4, one source per channel per Fig. 1 (PM1-6 / DRM1-6, BR3 inverted); 23 undocumented Batch3_DRMitraq runs kept with PM/DRM `not available`; Xevo Q-Tof from headers |
| PXD011377 | APPROVED | 1 | 8 | Denisovan mandible dentine, AmBic / Acid extracts x 3 runs (technical) + extraction blank |
| PXD011836-proteome | APPROVED | 2 | 360 | HeLa/Fucci FACS cell-cycle TMT10; second dissociation (CID) / MS2 analyzer (ion trap) columns on Fusion runs, inserted after `build` (it merges repeated columns) |
| PXD011836-phospho | APPROVED | 2 | 20 | TiO2 phospho, same channel map |
| PXD013480 | APPROVED | 1 | 6 | hTERT-RPE1 GFP vs GFP-WDFY2 pull-down; group map from RAW vial IDs and bait detection; 3 injections per arm technical |

Open audit flag: PXD010288-dda `non_integer_fraction` (major) stays until `corpus_audit.py` accepts negative fraction numbers; the rule targets misplaced FAIMS CVs.


## Audit

_Refreshed 2026-12-26 11:25 UTC_

| PXD | action | severity | findings |
|-----|--------|----------|----------|
| PXD010288 | `fix` | major | major:non_integer_fraction; info:review_approved; info:review_approved |
| PXD010817 | `promote` | minor | minor:possible_aliquot_split_sources; info:review_approved |
| PXD011377 | `promote` | info | info:biolrep_all_ones; info:review_approved |
| PXD011836 | `promote` | info | info:review_approved; info:review_approved |
| PXD013480 | `promote` | info | info:biolrep_all_ones; info:review_approved |
