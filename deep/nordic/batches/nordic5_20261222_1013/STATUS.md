# nordic5_20261222_1013 — status

Accessions: `batches/nordic5_20261222_1013/accessions.txt`
Branch: `nordic5_20261222_1013` (worktree `nordic5-fix2-172d1c`)
Audit: `sdrf-tools audit-corpus --root <bigbio main 2026-12-21> --accessions accessions.txt --local-annotations annotations --tsv` → `audit.tsv`

## Status

All 9 SDRFs (5 PXDs) are review-approved.

| PXD | File(s) | Gate | Rounds | Notes |
|-----|---------|------|--------|-------|
| PXD042229 | `PXD042229` (grafts, 48) | APPROVED | 2 | Xenograft rule: organism Homo sapiens, donor sex/age, `characteristics[xenograft]`; genotype + clinical-metadata template; mouse numbering inferred from Table S1 by correlation. |
| PXD042229 | `PXD042229-postmortem` (21, new) | APPROVED | 1 | AD vs control map inferred by correlating the deposited protein table with Table S3 (all 21 runs match, every one of the 5,040 assignments checked). |
| PXD041313 | `-DDA` (6) / `-DIA` (46) | APPROVED / APPROVED | 2 / 2 | Split DDA/DIA (structure rejected the mix). DDA: storage-year factor, biorep 1–3 per group. DIA: dia-acquisition template, windows 400/1200/25 from the deposited Bruker method; no factor (single condition). Combined file deleted. |
| PXD046423 | `PXD046423` (720) | APPROVED | 3 | Prep batch per TMT mix; per-mix pool aliquot sources with shared `SN=` list (a single pool source is impossible under `structure`); strain or breed for RBD variant; biorep 1..n per factor group; bioRxiv preprint added. |
| PXD031277 | `-DDA` (168) | APPROVED | 1 | Split DDA/DIA; `comment[peptide input]` mirrors the factor; 117 TMTpro runs excluded (no channel map deposited). |
| PXD031277 | `-DIA` (16) | APPROVED | 2 | dia-acquisition template; window 472–1143 / 39.5 and MS1 350–1400 from the PRIDE protocol + RAW method name; DLD-1 technical replicates follow run suffixes. |
| PXD021658 | `PXD021658` (270) | APPROVED | 3 | Factors added (experiment, sample type, stationary phase, flow rate, injection volume setting); spiked compound with CN/PS/QY; 9 preparation sources (supported by vial positions); technical replicate = run counter per source (a per-condition counter fails structure); Jan 17 vs Jan 22 BK/AngII preps = biological replicate 1/2. |

## Follow-ups (minor, non-blocking reviewer findings)

- PXD042229: manifest wording (graft suffix -1/-2 = hemisphere is an inference; control genotype `wild type` inferred); optional injected mass 2 ug.
- PXD041313-DIA: fix the instrument limitation text (PRIDE lists one instrument); save the 7z member list as evidence.
- PXD031277: add `characteristics[cellosaurus name]` and HeLa/DIA-line ancestry once Cellosaurus is reachable; optional developmental stage for Jurkat/SH-SY5Y; MOLM-13 MONDO AML M5a.
- PXD046423: optional second organism column (Mus musculus) on RBD+antibody and pool rows.
- PXD021658: optional blood/erythrocyte on Hb rows; note `comment[archive file]` has no ontology term.

Any change to an approved SDRF needs a fresh review.

## Audit

_Refreshed 2026-12-22 (after approvals), `audit.tsv`_

| PXD | action | severity | findings |
|-----|--------|----------|----------|
| PXD021658 | `promote` | info | review_approved |
| PXD031277 | `promote` | info | biolrep_all_ones ×2 (expected); review_approved ×2 |
| PXD041313 | `promote` | minor | DIA no_factors (single condition; `structure` rejects a constant factor); biolrep_all_ones (DIA, biopsies cannot be matched to patients); review_approved ×2 |
| PXD042229 | `promote` | info | review_approved ×2 |
| PXD046423 | `promote` | minor | possible_aliquot_split_sources (accepted pool-aliquot design); review_approved |

## Notes

- **Rate limit:** the PXD021658 worker and the PXD031277-DIA reviewer stopped on the 5-hour limit and were resumed with SendMessage after the reset.
- **Review gate:** in this worktree, `review-gate track/approve --cwd .` wrote straight into the main `.git/sdrf-adversarial-review/state.json`; the seeded worktree copy stayed unchanged. No merge-back was needed. Backup: `state.json.bak-nordic5_20261222_1013`.
- **`run_nordic_batch.py --init`** fails in a worktree (looks for `../sdrf-skills`); the audit was run directly.
- **`val2.sh`** hard-codes the main checkout for its convert-openms output; the batch used a patched copy (`$S/batch2/val2.sh`) that writes to the current dir.
