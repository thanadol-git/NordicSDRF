# nordic5_20261222_2122 — status

Accessions: `batches/nordic5_20261222_2122/accessions.txt`  
Branch: `nordic5_20261222_2122`  
Re-audit: `python3 scripts/run_nordic_batch.py nordic5_20261222_2122`

## Status

Source: the next five actionable PXDs from the audit `fix` queue (2026-12-22), skipping the PXDs covered by other batches and the blocked PXD008099, PXD026644 and PXD052229. One worker agent per PXD ran in parallel, and each SDRF went to a fresh `sdrf-adversarial-review` reviewer.

| PXD / SDRF | Gate | Rounds | Rows | Notes |
|-----|------|--------|------|-------|
| PXD048325-HeLa | APPROVED | 2 | 277 | New split (cell-lines rule rejects `not applicable` cell line on plasma rows). OT-2 plate reproducibility as one HeLa lysate with technical replicates 1-192 (round 1 failed on plate-level pseudo-replication); Evotip storage test (days and temperature from acquisition dates) as factor; 48 anisomycin phospho runs newly annotated (1 µM, 0-2 h, 12 wells per time point); TCEP/CAA; Astral vs Exploris 480 from RAW headers |
| PXD048325-plasma | APPROVED | 1 | 134 | New split. 48 checkpoint-inhibitor patients, pre-treatment (-1) vs on treatment (-2) as `treatment status` characteristic + factor (inferred from the paper's first/second sample, stated in manifest); biological replicate per patient; plasma load series at 100 SPD |
| PXD050784-human | APPROVED | 2 | 288 | HeLa/HepG2 PISA drug panel; clinical-metadata template; compound/dose/exposure duration mirror factors; 4 wells per condition = technical replicates of one lysate; DIA 361-1033 m/z, 13.7 m/z windows; 45 pilot RAWs excluded with per-subset reasons (round 1 failed on wrong exclusion reasons) |
| PXD050784-rat | APPROVED | 1 | 978 | Rat organ PISA panels; organ part, incubation temperature, exposure duration, treatment and compound factors; staurosporine concentration codes kept as free-text treatment (no unit stated); manifest wording corrected after approval (text only, SDRF unchanged) |
| PXD055973 | APPROVED | 1 | 269 | COVID-19 plasma DIA; `characteristics[cohort]` mirrors the factor; Cohort1 = validation (135), Cohort2 = derivation (80) inferred from run counts, stated in manifest; serum pool as one source with 4 technical replicates; all-`not available` survival factor removed |
| PXD060649 | APPROVED | 1 | 72 | New split: HCT116 HOIP KO / WT / N102D × TNF vs untreated × 5/15 min × 3 dishes, proteome arm; treatment, dose and sampling time mirror factors; `_1`/`_2` = technical replicates (separate Evotip slots) |
| PXD060649-phospho | APPROVED | 1 | 72 | New split: Zr-IMAC phospho arm of the same 36 samples; enrichment of phosphorylated protein; Phospho STY |
| PXD062414 | BLOCKED | 0 | 69 | Tendinopathy subject-to-group map (control / early / chronic) not deposited anywhere (PRIDE, file names, SampleInfo.xml, DIA-NN outputs, Europe PMC text and SI give counts only). SDRF repaired and validates; not sent to review; see report |

### Follow-up items (minor review findings, not fixed)
- PXD050784-rat: `DMF_01` sample code on one replicate; DIA scan window columns; quadriceps term (UBERON:0001377) for muscle. Each would change the approved SDRF.
- PXD060649 / -phospho: colon carcinoma (Cellosaurus) vs colorectal carcinoma; `characteristics[cellosaurus name]` and culture medium missing; acquisition-date batch (proteome arm, 11 vs 61 runs) not in a column.
- PXD055973: `comment[sample type]` free text; DIA scan window 350-1650 m/z not added; 32 blank runs left out.
- PXD048325-HeLa: Cellosaurus CVCL_0030 record could not be fetched into evidence (site timed out).
- PXD048325: 36 `Cells_Phos` and 64 `FH_SA` runs not annotated (design not deposited).

### Tooling notes
- `run_nordic_batch.py --init` creates the batch folder but its audit step fails inside a git worktree (it looks for `sdrf-skills` relative to the repo root); the audit was run with `sdrf-tools audit-corpus` directly (`audit_pre.tsv`, `audit_post.tsv`).
- Review-gate state lives in the common git dir (`.git/sdrf-adversarial-review/state.json`), shared by worktrees, so approvals recorded here are already in the main checkout's gate; no merge step is needed.
- The shared scratchpad `val2.sh` appends its convert-openms block to a hard-coded main-checkout path; this batch used a copy that writes relative to `$PWD`.
