# nordic5_20261227_2005 — status

Accessions: `batches/nordic5_20261227_2005/accessions.txt`  
Branch: `nordic5_20261227_continue` (worktree `.claude/worktrees/nordic5_20261227_2005`)  
Re-audit: `python3 scripts/run_nordic_batch.py nordic5_20261227_2005`

## Status

Source: refreshed Nordic `annotate` queue (2026-12-27), next five PXDs absent from BigBio upstream `main` (`datasets/` and `sandbox/`) with no BigBio PR. One worker agent per PXD in parallel.

| PXD / SDRF | Gate | Rounds | Rows | Notes |
|-----|------|--------|------|-------|
| PXD020833 | BLOCKED | 0 | 0 | Norway / rest of country; sample map for WT/20/23/24 labels unpublished |
| PXD021191 | REVIEW_FAILED | 2 | 25 | Denmark / rest of country; second FAIL: ProAlanase has no MS term; HeLa disease source-order issue remains; unattended stop after two FAIL rounds |
| PXD022368-milk-powder | CONTRIBUTED | 1 | 1 | Denmark / Copenhagen; fresh independent PASS (nordic5-20261228-r1); [#11764](https://github.com/bigbio/sdrf-annotated-datasets/pull/11764) `datasets/` with eggshell, blank, limescale |
| PXD022368-dental-calculus | REVIEW_FAILED | 2 | 3 | Denmark / Copenhagen; re-review FAIL: organism part not available; FASP calculus RAW files unclaimed; unattended stop after two FAIL rounds |
| PXD022368-eggshell | CONTRIBUTED | 2 | 1 | Denmark / Copenhagen; fresh independent PASS (nordic5-20261228-r1); [#11764](https://github.com/bigbio/sdrf-annotated-datasets/pull/11764) |
| PXD022368-blank | CONTRIBUTED | 1 | 1 | Denmark / Copenhagen; fresh independent PASS (nordic5-20261228-r1); [#11764](https://github.com/bigbio/sdrf-annotated-datasets/pull/11764) |
| PXD022368-limescale | CONTRIBUTED | 1 | 1 | Denmark / Copenhagen; fresh independent PASS (nordic5-20261228-r1); [#11764](https://github.com/bigbio/sdrf-annotated-datasets/pull/11764) |
| PXD022368 FASP | BLOCKED | 0 | 0 | six FASP RAW files; digest protocol unpublished |
| PXD023300 | BLOCKED | 1 | 180 | Sweden / rest of country; reconstructed SDRF retained after FAIL; author TMTpro channel-to-immunogen map unpublished |
| PXD024126 | BLOCKED | 0 | 0 | Sweden / rest of country; TMT channel-to-sample map unpublished |
