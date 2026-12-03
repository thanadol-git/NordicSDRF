# Sweden unblock pilot 2 (2026-12-03)

First batch through the new unblock tooling (`docs/unblock.md`,
`scripts/blocked_inventory.py`, `daily_queue.py --mode unblock`,
`sdrf-skills:sdrf-unblock`).

Queue: [`results/queue/2026-12-03_sweden-unblock.txt`](../queue/2026-12-03_sweden-unblock.txt)
(top 5 Sweden by recoverability, skipping `datasets/` ∪ `sandbox/` corpus).

| PXD | City | Prior | Outcome | Notes |
|---|---|---|---|---|
| PXD039256 | Stockholm | still blocked (pilot 1) | **still blocked** | TMT `sample_info` = code→channel only; no genotype/IPMS map (2026-12-03) |
| PXD026313 | Gothenburg | blocked | **annotated** (datasets_pending_review) | 420-row TMT+LFQ SDRF, 177/177 RAW; `parse_sdrf` pass; review-gate not run |
| PXD021266 | Lund | blocked | **sandbox** (8/45 DDA) | `PXD021266-dda.sdrf.tsv` + BRIEF; 37 MS1 HDX still blocked; review-gate pending before upstream |
| PXD021338 | Lund | still blocked (pilot 1) | **still blocked** (local); upstream `datasets/` has SDRF with `individual=not available` | SI/msf lack donor↔MII map; do not invent from filenames |
| PXD069119 | Stockholm | blocked | **still blocked** | PD xlsx has 16-plex groups (Carr/DMSO/MTX/Nor/Rap/Sta) but no fra_##×channel×rep map; Nor undefined |

Skipped by queue (local `BLOCKED.md` but already in upstream corpus): e.g. PXD012524, PXD003764.

## Yield

| Outcome | Count | Accessions |
|---------|------:|------------|
| Annotated (`datasets_pending_review`) | 1 | PXD026313 |
| Sandbox (partial) | 1 | PXD021266 |
| Still blocked | 3 | PXD039256, PXD021338, PXD069119 |

**2/5** moved forward (same order of magnitude as pilot 1’s 9/20). Await `review-gate` for PXD026313 and PXD021266 before contribute.

Sandbox BLOCKED notes for the three still-blocked accessions: [PRS.md](../pr_updates/2026-12-03_sweden-unblock-2/PRS.md) (#5951–#5953).
