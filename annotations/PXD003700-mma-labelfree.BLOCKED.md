# PXD003700-mma-labelfree — REVIEW_FAILED

Independent re-review of `annotations/PXD003700-mma-labelfree.sdrf.tsv` (sha256 `9cc38850e38b8de5634394f6ad611a6bad2ea6ebdbb4bba023b40e8a1c34602e`) returned FAIL. The file is not contributed. The SDRF bytes were left unchanged.

## Open blocker and important findings

1. **Rules SILAC blocker.** `sdrf-tools rules` with the PRIDE record exits 1 because every row is `label free sample` while the project record registers SILAC. File-level MaxQuant and two checksum-matched RAW spectra support unlabelled ARG_MET runs, but contribution still requires rules to report no blocker. Recoding these rows as SILAC would contradict that file-level evidence.
2. **Biological replicate inferred.** Replicate 1 for exp1 and 2 for exp2 is not stated by PRIDE, the abstract, MaxQuant, or RAW headers.
3. **Exp2 search settings unsupported.** Cleavage agent, fragment tolerance, and modifications on 27 exp2 rows are copied from the exp1 MaxQuant deposit, which covers only the 28 `20150313_*` files. The cleavage-agent column cannot be `not available`.
4. **Exp2 label-free unverified.** Label-free on 26 exp2 files other than `exp2_GndCl_05.raw` is not verified file by file.
5. **Treatment expansions unsupported.** `GndCl` and `RIPA` are expanded to guanidine hydrochloride and RIPA buffer lysis with no readable source naming those reagents.

## What would unblock

A readable methods or deposited search covering the exp2 files, plus a rules path that does not treat the project-level SILAC field as applying to these unlabelled runs. Do not recode the sibling as SILAC. Do not bypass the closed-access bot wall.

Unattended repair stopped because the remaining contribute blockers need evidence or a rules exception that does not exist here.

## Review

Report: `annotations/PXD003700-mma-labelfree.review.json`  
Provenance: FAIL review recorded as entries[4]. No approval receipt.
