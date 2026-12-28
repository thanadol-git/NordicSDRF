# nordic5_20261227_2205 — status

Accessions: `batches/nordic5_20261227_2205/accessions.txt`  
Branch: `nordic5_20261227_continue` (worktree `.claude/worktrees/nordic5_20261227_2005`)  
Previous batch: `nordic5_20261227_2005` held on blocked / review-failed files.

## Status

Source: refreshed Nordic unpublished queue after `nordic5_20261227_2005`. Next five PXDs absent from BigBio upstream `main` (`datasets/` and `sandbox/`) with no BigBio PR. PRIDE country confirmed on the project record. One worker agent per PXD in parallel.

| PXD / SDRF | Gate | Rounds | Rows | Notes |
|-----|------|--------|------|-------|
| PXD025837 | BLOCKED | 0 | 0 | Sweden; PRIDE countries=['Sweden']; TMTpro channel-to-sample map unpublished; no SDRF built |
| PXD027331 | CONTRIBUTED | 2 | 32 | Denmark; round-2 independent PASS (nordic5-20261228-r2) on observed RT spans; [#11759](https://github.com/bigbio/sdrf-annotated-datasets/pull/11759) `datasets/` |
| PXD029144 | SKIP_PUBLISHED | 2 | 12 | Norway; local round-2 FAIL retained; BigBio datasets/PXD029144 now exists (pride-scp-sdrf v0.5.5); do not overwrite |
| PXD029885-intact | BLOCKED | 1 | 21 | Denmark; repair recorded Full MS only; parse fails; PRIDE:0000659 has no Full MS term and not available is forbidden; unattended stop |
| PXD029885-bottomup | CONTRIBUTED | 3 | 6 | Denmark; ETD added beside HCD; round-3 PASS (nordic5-20261228-r3); [#11774](https://github.com/bigbio/sdrf-annotated-datasets/pull/11774) `datasets/` with aosm |
| PXD029885-aosm | CONTRIBUTED | 3 | 1 | Denmark; sample material + stepped CE added; round-3 PASS (nordic5-20261228-r3); [#11774](https://github.com/bigbio/sdrf-annotated-datasets/pull/11774) |
| PXD029885 | BLOCKED | 0 | 0 | Six deposited RAWs unannotated: StcE/BT4244 have no PSI-MS cleavage term; HC12 identity unpublished |
| PXD033394-mouse-heart-tmt | CONTRIBUTED | 1 | 6 | Sweden; fresh independent PASS (nordic5-20261228-r1); [#11763](https://github.com/bigbio/sdrf-annotated-datasets/pull/11763) `datasets/` with fly-mitochondria-tmt |
| PXD033394-fly-mitochondria-tmt | CONTRIBUTED | 1 | 96 | Sweden; fresh independent PASS (nordic5-20261228-r1); [#11763](https://github.com/bigbio/sdrf-annotated-datasets/pull/11763) |
| PXD033394-fly-dmangel-silaf-ip | REVIEW_FAILED | 2 | 8 | Sweden; round-2 FAIL: search mods unsupported without MaxQuant parameter file; unattended stop after two failed rounds |
| PXD033394-fly-cg13850-lf-ip | REVIEW_FAILED | 1 | 8 | Sweden; independent FAIL: mixed-record label BLOCKER; unsupported Carbamidomethyl; unattended stop, do not relabel these runs |
