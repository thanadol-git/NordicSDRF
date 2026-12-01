# UAE last 15 batch

Selected the 15 highest distinct accessions across `lists/uae/*.txt` on
2026-12-01. The selection and per-PXD state are in
`results/queue/2026-12-01_uae-last-15.txt`.

- 1 already has a local SDRF: `PXD051250`.
- 1 already has a community corpus SDRF: `PXD069033`.
- 13 require annotation.

`results/uae/last15_source_audit.tsv` records the available city-candidate
evidence and PRIDE project links for all 13, with publication links confirmed
for five. The title field is only the excerpt stored in the earlier candidate
scan, not a complete project record. `PXD050411.evidence.md` records methods
from its open publication for use after the deposited file list is available.

The title of `PXD078124` mentions metabolomics, but its [indexed project
abstract](https://www.omicsdi.org/dataset/pride/PXD078124) describes paired
proteomic and metabolomic analysis. Its proteomics component still needs to be
checked against the deposited files; it was not excluded based on the title.

Annotation is awaiting source records. This environment could not resolve the
PRIDE API host, and the PRIDE project page loaded without project details or a
file list. Publication-level technical methods gathered for `PXD050411` are
explicitly separated from row-level claims. No sample-to-file mapping or
ontology value has been inferred from accession numbers or study titles. Provide the public
PRIDE project records and deposited file lists for the 13 pending PXDs, plus
papers and supplements where available, before building SDRFs. Then run the
`sdrf-skills` build, validation, and independent review workflow per PXD.
