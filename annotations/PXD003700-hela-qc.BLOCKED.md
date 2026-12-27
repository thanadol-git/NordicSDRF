# PXD003700-hela-qc — REVIEW_FAILED

Independent re-review of `annotations/PXD003700-hela-qc.sdrf.tsv` (sha256 `0f88ef23884b4bbefc8f364865fdcb40b2fdcf042212819a9dd6842934b3c192`) returned FAIL. The file is not contributed. The SDRF bytes were left unchanged.

## Open important finding

1. **Trypsin unsupported.** `comment[cleavage agent details]` is `NT=Trypsin;AC=MS:1001251`. MaxQuant `summary.txt` lists Trypsin/P only for 28 other `20150313_*` files, not this 20150327 HeLa maintenance run. PRIDE protocol and the open abstract do not name an enzyme. The cleavage-agent column cannot be `not available`.

## What would unblock

Readable Methods or a deposited search/design table that covers this HeLa QC digest and names the enzyme. Do not copy Trypsin from the unrelated 20150313 search. Do not bypass the closed-access bot wall.

Unattended repair stopped because this finding needs evidence that does not exist here.

The reviewer did not uphold the project-level `sdrf-tools rules` SILAC blocker for this run: the RAW header has no SILAC token and the maintenance method is unlabelled.

## Review

Report: `annotations/PXD003700-hela-qc.review.json`  
Provenance: FAIL review recorded as entries[4]. No approval receipt.
