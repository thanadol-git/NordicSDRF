# PXD018988 evidence and sandbox annotation

Six accession-matched RAW files, `JV01-1/2/3.raw` and `JV02-1/2/3.raw`, map one-to-one to six deposited LFQ study samples. Each RAW header names the same `120 MIN Top15 4uL.meth` acquisition method; header hashes and source URLs are in `raw_method_excerpt.json`. The LFQ `StudyDefinition` names all six samples but leaves factor assignments empty, as recorded in `lfq_study_excerpt.json`.

The [published study](https://doi.org/10.3389/fmicb.2024.1343541) compares 2 mM and 60 mM phosphate after 48 hours but does not state whether `JV01` or `JV02` is which condition. The parser-valid six-run SDRF therefore remains in `../../sandbox/PXD018988/` with the phosphate factor unassigned. A fresh independent final-path review failed because that missing key prevents interpretation of the central comparison; see `PXD018988.review.promoted.json`. A submitter key or another accession-matched sample-level source is needed before promotion.
