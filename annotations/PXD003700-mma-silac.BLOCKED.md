# PXD003700-mma-silac — REVIEW_FAILED

Independent re-review of `annotations/PXD003700-mma-silac.sdrf.tsv` (sha256 `6a5386f78de57e699f9db92d4316d64a69dda9540c80289ad0485f8ebe840d15`) returned FAIL. The file is not contributed.

## Open important findings

1. **Heavy treatment unsupported.** The 56 MMA-SILAC RAW names contain `_light` only. Heavy `control` is inferred from sibling proteome filenames `siPRMT1/5light-controlheavy`.
2. **Heavy biological replicates unsupported.** Heavy channels are numbered 1–4, which asserts four control cultures. No readable source distinguishes four cultures from one shared heavy lysate.
3. **Search modifications unsupported.** Carbamidomethyl, Oxidation, Acetyl, and Methyl are carried from a MaxQuant search of 28 other `20150313_*` files. Observed CAM immonium does not establish search roles. These columns allow `not available`.
4. **Trypsin unsupported.** PRIDE, the abstract, and the 56 MMA files do not name the digest enzyme. MaxQuant `Trypsin/P` applies to the other subset. The cleavage-agent column cannot be `not available`.

## What would unblock

Readable Methods or a deposited search/design table that covers these 56 MMA-SILAC RAW files and states the heavy-channel identity, independent culture counts, digest enzyme, and searched modifications. Do not bypass the closed-access bot wall.

Search modifications could be set to `not available`, but that alone would not clear the unpublished enzyme or heavy-channel findings. Unattended repair stopped because those findings need evidence that does not exist here.

## Review

Report: `annotations/PXD003700-mma-silac.review.json`  
Provenance: FAIL review recorded as entries[4]. No approval receipt.
