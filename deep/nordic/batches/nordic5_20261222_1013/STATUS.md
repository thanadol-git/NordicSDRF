# nordic5_20261222_1013 — status

Accessions: `batches/nordic5_20261222_1013/accessions.txt`
Branch: `nordic5_20261222_1013` (worktree `nordic5-fix2-172d1c`)
Audit: `sdrf-tools audit-corpus --root <bigbio main 2026-12-21> --accessions accessions.txt --local-annotations annotations --tsv` → `audit.tsv`

## Status (in progress — usage limit reached before finishing)

| PXD | File(s) | Gate | Rounds | Notes |
|-----|---------|------|--------|-------|
| PXD042229 | `PXD042229` (grafts, 48) | APPROVED | 2 | Xenograft rule: organism Homo sapiens, donor sex/age, `characteristics[xenograft]`; genotype + clinical-metadata template; mouse numbering inferred from Table S1 by correlation. |
| PXD042229 | `PXD042229-postmortem` (21, new) | APPROVED | 1 | AD vs control map inferred by correlating the deposited protein table with Table S3 (all 21 runs match, every one of the 5,040 assignments checked). |
| PXD041313 | `-DDA` (6) / `-DIA` (46) | APPROVED / APPROVED | 2 / 2 | Split DDA/DIA (structure rejected the mix). DDA: storage-year factor, biorep 1–3 per group. DIA: dia-acquisition template, windows 400/1200/25 from the deposited Bruker method; no factor (single condition). Combined file deleted. |
| PXD046423 | `PXD046423` (720) | APPROVED | 3 | Prep batch per TMT mix; per-mix pool aliquot sources with shared `SN=` list (a single pool source is impossible under `structure`); strain or breed for RBD variant; biorep 1..n per factor group; bioRxiv preprint added. |
| PXD031277 | `-DDA` (168) | APPROVED | 1 | Split DDA/DIA; `comment[peptide input]` mirrors the factor; 117 TMTpro runs excluded (no channel map deposited). |
| PXD031277 | `-DIA` (16) | PENDING | r2 review running at cutoff | r1 FAIL: dia-acquisition template, window columns; fixed. |
| PXD021658 | `PXD021658` (270) | PENDING | r1 FAIL; r2 fixes in progress at cutoff | Factors added (experiment, sample type, stationary phase, flow rate, injection volume setting); spiked compound; 9 preparation sources; technical replicate = run counter per source (a per-condition counter fails structure). Needs val2 + fresh review. |

## Remaining

- PXD021658: confirm val2/audit clean, `review-gate track`, fresh review.
- PXD031277-DIA: read the r2 review result in `annotations/PXD031277-DIA.review.json`; fix and re-review if FAIL.
- Rewrite `annotations/<PXD>.report.md` with `$S/batch2/report.py <PXD-file> <templates> <rounds>` (for split files, the old `PXD031277.report.md` / `PXD041313.report.md` need replacing).
- Minor reviewer follow-ups (non-blocking): PXD042229 manifest wording (hemisphere, control genotype inferred); PXD041313-DIA instrument limitation text + save 7z member list; PXD031277-DDA HeLa ancestry/cellosaurus name.

## Notes

- **Review gate:** in this worktree, `review-gate track/approve --cwd .` wrote straight into the main `.git/sdrf-adversarial-review/state.json`; the seeded worktree copy stayed unchanged. No merge-back was needed. Backup: `state.json.bak-nordic5_20261222_1013`.
- **`run_nordic_batch.py --init`** fails in a worktree (looks for `../sdrf-skills`); the audit was run directly.
- **`val2.sh`** hard-codes the main checkout for its convert-openms output; the batch used a patched copy (`$S/batch2/val2.sh`) that writes to the current dir.
