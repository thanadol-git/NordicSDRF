# nordic5_20261227_2005 — status

Accessions: `batches/nordic5_20261227_2005/accessions.txt`  
Branch: `nordic5_20261227_continue` (worktree `.claude/worktrees/nordic5_20261227_2005`)  
Re-audit: `python3 scripts/run_nordic_batch.py nordic5_20261227_2005`

## Status

Source: refreshed Nordic `annotate` queue (2026-12-27), next five PXDs absent from BigBio upstream `main` (`datasets/` and `sandbox/`) with no BigBio PR. One worker agent per PXD in parallel.

| PXD / SDRF | Gate | Rounds | Rows | Notes |
|-----|------|--------|------|-------|
| PXD020833 | BLOCKED | 0 | 0 | Norway / rest of country; sample map for WT/20/23/24 labels unpublished |
| PXD021191 | REVIEW_PENDING | 1 | 25 | Denmark / rest of country; repaired after FAIL to `022ec83b…`; parse_sdrf still errors on `NT=ProAlanase`; independent re-review not recorded |
| PXD022368-milk-powder | REVIEW_PASS | 1 | 1 | Denmark / Copenhagen; independent PASS; hold contribution until remaining PXD022368 siblings resolve |
| PXD022368-dental-calculus | REVIEW_FAILED | 2 | 3 | Denmark / Copenhagen; re-review FAIL: organism part not available; FASP calculus RAW files unclaimed; unattended stop after two FAIL rounds |
| PXD022368-eggshell | REVIEW_PASS | 2 | 1 | Denmark / Copenhagen; re-review PASS after GASP-only scope note; hold contribution until remaining PXD022368 siblings resolve |
| PXD022368-blank | REVIEW_PASS | 1 | 1 | Denmark / Copenhagen; independent PASS; hold contribution until remaining PXD022368 siblings resolve |
| PXD022368-limescale | REVIEW_PASS | 1 | 1 | Denmark / Copenhagen; independent PASS; hold contribution until remaining PXD022368 siblings resolve |
| PXD022368 FASP | BLOCKED | 0 | 0 | six FASP RAW files; digest protocol unpublished |
| PXD023300 | REVIEW_FAILED | 1 | 180 | Sweden / rest of country; FAIL: unpublished TMT channel-to-immunogen map; collision energy omitted |
| PXD024126 | BLOCKED | 0 | 0 | Sweden / rest of country; TMT channel-to-sample map unpublished |
