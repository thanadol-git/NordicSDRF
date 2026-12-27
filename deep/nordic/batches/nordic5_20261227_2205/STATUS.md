# nordic5_20261227_2205 — status

Accessions: `batches/nordic5_20261227_2205/accessions.txt`  
Branch: `nordic5_20261227_continue` (worktree `.claude/worktrees/nordic5_20261227_2005`)  
Previous batch: `nordic5_20261227_2005` held on blocked / review-failed files.

## Status

Source: refreshed Nordic unpublished queue after `nordic5_20261227_2005`. Next five PXDs absent from BigBio upstream `main` (`datasets/` and `sandbox/`) with no BigBio PR. PRIDE country confirmed on the project record. One worker agent per PXD in parallel.

| PXD / SDRF | Gate | Rounds | Rows | Notes |
|-----|------|--------|------|-------|
| PXD025837 | BLOCKED | 0 | 0 | Sweden; PRIDE countries=['Sweden']; TMTpro channel-to-sample map unpublished; no SDRF built |
| PXD027331 | REVIEW_FAILED | 1 | 32 | Denmark; PRIDE countries=['Denmark']; independent FAIL: chromatography duration is planned 200 min, not observed RT span; repair in progress |
| PXD029144 | REVIEW_FAILED | 2 | 12 | Norway; round-2 FAIL: missing factor value[sampling time] for 3 h vs 8 h; 8 h worm size still not available; unattended stop after two failed rounds |
| PXD029885-intact | BLOCKED | 1 | 21 | Denmark; repair recorded Full MS only; parse fails; PRIDE:0000659 has no Full MS term and not available is forbidden; unattended stop |
| PXD029885-bottomup | REVIEW_PASS | 2 | 6 | Denmark; independent PASS after culture-medium and sample-material repair; held with sibling files until the PXD029885 set settles |
| PXD029885-aosm | REVIEW_PASS | 2 | 1 | Denmark; independent PASS after ETD+HCD repair; held with sibling files until the PXD029885 set settles |
| PXD029885 | BLOCKED | 0 | 0 | Six deposited RAWs unannotated: StcE/BT4244 have no PSI-MS cleavage term; HC12 identity unpublished |
| PXD033394-mouse-heart-tmt | REVIEW_PASS | 1 | 6 | Sweden; independent PASS; held with sibling files until the PXD033394 set settles |
| PXD033394-fly-mitochondria-tmt | REVIEW_PASS | 1 | 96 | Sweden; independent PASS; held with sibling files until the PXD033394 set settles |
| PXD033394-fly-dmangel-silaf-ip | REVIEW_FAILED | 2 | 8 | Sweden; round-2 FAIL: search mods unsupported without MaxQuant parameter file; unattended stop after two failed rounds |
| PXD033394-fly-cg13850-lf-ip | REVIEW_FAILED | 1 | 8 | Sweden; independent FAIL: mixed-record label BLOCKER; unsupported Carbamidomethyl; unattended stop, do not relabel these runs |
