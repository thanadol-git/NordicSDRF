# nordic5_20261217_2258 — status

Accessions: `batches/nordic5_20261217_2258/accessions.txt`  
Branch: `nordic5_20261217_2258`  
Re-audit: `python3 scripts/run_nordic_batch.py nordic5_20261217_2258 --root ../sdrf-annotated-datasets --no-branch`

## Status

Source: corpus audit, existing local SDRFs that need an independent review. When the gate was read correctly, the `review` action held only 4 PXDs:

- PXD024346, PXD061059 and PXD074110 were taken.
- PXD052229 was left out: it is already BLOCKED, see `annotations/PXD052229.BLOCKED.md`.

Two more were added: PXD016289 and PXD051032. Their only audit finding was `review_missing`, although their action was `fix`. PXD009158 was skipped: it was escalated earlier and needs the closed paper. The five PXDs another session is fixing were excluded: PXD004055, PXD006361, PXD006932, PXD008099 and PXD008988.

| PXD | Gate | Rounds | Rows | Notes |
|-----|------|--------|------|-------|
| PXD024346 | APPROVED | 2 | 6 | San Teodoro dental calculus + petrous bone (ST3/ST5) + 2 extraction blanks. The 2019 bone runs are Q Exactive HF-X per the RAW headers (PRIDE says HF). Blanks have factor `not applicable` and biological replicate 1/2. Tolerances are the MaxQuant Orbitrap defaults the protocol says were kept. |
| PXD061059 | APPROVED | 2 | 15 | NXT2/NXF3/NXT1 pulldowns + rabbit/mouse IgG from one donor's testis lysate. The triplicate pulldowns are now technical replicates 1–3 of one source per bait. Added `treatment` = hormone therapy (transgender donor) and collision energy 28% NCE (RAW header). |
| PXD074110 | APPROVED | 1 | 66 | HLMVEC catecholamine/TNF time course, timsTOF Pro. Noradrenaline uses the NCIT label `l-norepinephrine`. |
| PXD016289 | APPROVED | 1 | 20 | Triceps sedentary vs trained (n=5 each), MED-FASP Lys-C/trypsin fractions. The 2 C2C12 library runs were split to the sibling below. The 77 BN-PAGE slice runs are excluded: the deposited design names slices only, with no lane or group. Developmental stage → not available. |
| PXD016289-c2c12 | APPROVED | 2 | 2 | New sibling: C2C12 myotube match-between-runs library. Cell-lines template; C3H / female / 2M / skeletal muscle from Cellosaurus. |
| PXD051032 | APPROVED | 2 | 54 | Aldh5a1 KO vs WT mouse brain regions, diaPASEF. Genotype per mouse is **inferred** from the deposited ALDH5A1 (Q8BWF0) signal: a clean 8/10 split, the same in all 3 regions, and both reviewers judged it evidence-based. Changes: dia-acquisition template added; biological replicate numbered per genotype; `hippocampal formation`. |

Every SDRF was moved to `comment[sdrf version]` v2.0.0. Evidence was re-fetched into `annotations/evidence/<PXD>/`. Each validation log has a batch round, with each template validated in its own call from PXD051032 round 2 onward.

### Notes

- **Review gate in a worktree.** This batch ran in a git worktree, where the gate state is `.git/worktrees/<name>/sdrf-adversarial-review/state.json`. That file starts empty, so the audit showed nearly every local SDRF as `review_missing`. It was seeded from the main state. The 6 approvals were then merged back into `.git/sdrf-adversarial-review/state.json`, with a backup at `state.json.bak-nordic5_20261217_2258`.
- **Batch script.** `run_nordic_batch.py` looks for sdrf-skills and sdrf-annotated-datasets relative to the repo root, so it fails inside a worktree. Pass `--root`; the audit here was run directly with `sdrf-tools audit-corpus`.
- **Usage limit.** The first PXD051032 reviewer stopped on the account usage limit before doing any work. A fresh reviewer was dispatched after the reset.

## Audit

_Refreshed 2026-12-18 (after approvals)_

| PXD | action | severity | findings |
|-----|--------|----------|----------|
| PXD024346 | `promote` | info | review_approved |
| PXD061059 | `promote` | info | biolrep_all_ones (expected: one donor); review_approved |
| PXD074110 | `promote` | info | review_approved |
| PXD016289 | `promote` | minor | no_factors (C2C12 library sibling, intended); review_approved ×2 |
| PXD051032 | `promote` | info | review_approved |
