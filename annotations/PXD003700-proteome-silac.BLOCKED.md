# PXD003700-proteome-silac — REVIEW_FAILED

Independent re-review of `annotations/PXD003700-proteome-silac.sdrf.tsv` (sha256 `9e2e89ba009e80471bbf90ef8d2ad950e0be65f1dac3ca1ad1d2bbd453febed2`) returned FAIL. The file is not contributed.

## Open important findings

1. **Search modifications unsupported.** Carbamidomethyl, Oxidation, Acetyl, and SILAC labels UNIMOD:259/267 are not backed by a deposited search of these 28 proteome RAW files. The only MaxQuant export covers 28 other `20150313_*` GndCl/RIPA runs.
2. **Trypsin unsupported.** PRIDE does not name the enzyme. Trypsin was taken from that unrelated search. The paper is closed and Methods were not read.
3. **Biological-replicate numbering unsupported.** Heavy-control channels are numbered 1 vs 2 without a culture count.

## What would unblock

Readable Methods or a deposited search/parameter file that covers these 28 proteome SILAC RAW files and states the digest enzyme, searched modifications, and independent culture counts. Do not bypass the closed-access bot wall.

## Review

Report: `/tmp/nordic-promote-triage/reviews/PXD003700-proteome-silac.review.json` (no longer on disk as of 2026-12-29; only its digest `a47b8f87…` and findings in provenance entries[4] remain. `annotations/PXD003700-proteome-silac.review.json` is still the old PASS for `36e00706…`, not this FAIL.)  
Provenance: FAIL review recorded as entries[4]. No approval receipt.
