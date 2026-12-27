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
| PXD029144 | REVIEW_PENDING_EXTERNAL | 0 | 8 | Norway; PRIDE countries=['Norway']; 3 h LFQ annotated; 8 h SW/LW map blocked; independent review dispatched |
| PXD029885 | IN_PROGRESS | 0 | 0 | Denmark / Copenhagen; PRIDE countries=['Denmark']; prior local report said run map incomplete; re-verify from sources |
| PXD033394-mouse-heart-tmt | REVIEW_PASS | 1 | 6 | Sweden; independent PASS; held with sibling files until the PXD033394 set settles |
| PXD033394-fly-mitochondria-tmt | REVIEW_PASS | 1 | 96 | Sweden; independent PASS; held with sibling files until the PXD033394 set settles |
| PXD033394-fly-dmangel-silaf-ip | REVIEW_FAILED | 1 | 8 | Sweden; independent FAIL: RAW NCE 28 and MS1 350-1600 vs paper; incomplete MaxQuant mods; disease split; DTT wash recorded as reduction; repair in progress |
| PXD033394-fly-cg13850-lf-ip | REVIEW_PENDING_EXTERNAL | 0 | 8 | Sweden; fly CG13850 label-free IP; rules exit 1 because mixed PRIDE record lists TMT/SILAC; independent review dispatched |
