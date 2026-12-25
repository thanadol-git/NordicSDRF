# nordic5_20261225_0006 — status

Accessions: `batches/nordic5_20261225_0006/accessions.txt`  
Branch: `nordic5_20261225_0006` (worktree `.claude/worktrees/nordic5_20261225_0006`)  
Re-audit: `python3 scripts/run_nordic_batch.py nordic5_20261225_0006`

## Status

Source: Nordic `annotate` queue (2026-12-25), next five PXDs without local files. One worker agent per PXD in parallel; each SDRF passed a fresh-context `sdrf-adversarial-review` with approval recorded in the review gate.

| PXD / SDRF | Gate | Rounds | Rows | Notes |
|-----|------|--------|------|-------|
| PXD003637-soluble-pretails | APPROVED | 1 | 272 | RT2 mouse iTRAQ8, Ctsz KO vs WT; channel map from Table S1 (pellet IDs for two conflicting soluble WT IDs); mzXML only (no vendor raw deposited) |
| PXD003637-pellet-pretails | APPROVED | 1 | 240 | as above, pellet fraction |
| PXD003637-soluble-tails | APPROVED | 2 | 224 | TAILS N-terminal enrichment in `enrichment process` |
| PXD003637-pellet-tails | APPROVED | 2 | 224 | as above, pellet fraction |
| PXD003700-mma-labelfree | APPROVED | 1 | 55 | HEK293 methylarginine, GndCl vs RIPA lysis; Q Exactive HF from all 140 headers |
| PXD003700-mma-silac | APPROVED | 2 | 112 | EPZ inhibitor (compound not named in any readable source) |
| PXD003700-proteome-silac | APPROVED | 2 | 56 | channel map from file names |
| PXD003700-hela-qc | APPROVED | 1 | 1 | `exp2_GndCl_14.raw` is a HeLa instrument QC run |
| PXD004179 | APPROVED | 1 | 57 | Archaeon growth stages Early/Mid/Late (`growth condition`, OD-defined) x BR1-3; holds all 45 PXD003102 raw files plus 23; SCX = Late BR1 tech reps 8/9 |
| PXD004179-gel | APPROVED | 1 | 8 | gel bands |
| PXD004179-ecoli | APPROVED | 2 | 3 | E. coli digest; stepped HCD 27/30/33 NCE |
| PXD004082 | BLOCKED | — | — | NEC/sepsis vs control per pig not deposited; 54 RAW vs 28 pigs; paper behind bot checks |

Not committed: PXD005359 (already in BigBio `datasets/`; worker stopped).


## Audit

_Refreshed 2026-12-25 16:07 UTC_

| PXD | action | severity | findings |
|-----|--------|----------|----------|
| PXD003637 | `inspect` | info | info:review_approved; info:review_approved; info:review_approved; info:review_approved |
| PXD003700 | `promote` | info | info:review_approved; info:review_approved; info:review_approved; info:review_approved |
| PXD004082 | `inspect` | info | — |
| PXD004179 | `promote` | minor | minor:no_factors; info:biolrep_all_ones; info:review_approved; info:review_approved |
| PXD005359 | `keep` | minor | minor:generic_source_names |
