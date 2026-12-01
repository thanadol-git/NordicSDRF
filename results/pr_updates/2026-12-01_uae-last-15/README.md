# UAE last 15 batch

Selected the 15 highest distinct accessions across `lists/uae/*.txt` on
2026-12-01. The selection and per-PXD state are in
`results/queue/2026-12-01_uae-last-15.txt`.

- 1 already has a local SDRF: `PXD051250`.
- 1 already has a community corpus SDRF: `PXD069033`.
- 13 require annotation.

`results/uae/last15_source_audit.tsv` records the city-candidate evidence,
source links, and current annotation state for the 13 pending accessions. The
title field is only the excerpt stored in the earlier candidate scan.

As of 2026-12-01, `PXD050411` has a 16-row draft SDRF and an accession-bound
ProteomeXchange file manifest. Structural validation passed, but independent
review failed because the four raw files in each condition are not explicitly
mapped to biological sources, and the online ontology check could not run.
The draft is not approved. `PXD051730` has a PRIDE-sourced inventory of eight
RAW, eight PEAK, and one RESULT file; sample mapping is still being assessed.
PRIDE project pages for `PXD070849` and `PXD079661` are also readable in the
in-app browser. Individual file inventories for these two are not yet saved.

The title of `PXD078124` mentions metabolomics, but its [indexed project
abstract](https://www.omicsdi.org/dataset/pride/PXD078124) describes paired
proteomic and metabolomic analysis. Its proteomics component still needs to be
checked against the deposited files; it was not excluded based on the title.

The in-app browser can now read some PRIDE project pages and the PRIDE file
API. Direct shell DNS/API access still fails. Continue collecting accession-bound
file lists and sample-level evidence, then run the `sdrf-skills` build,
validation, and independent review workflow for each new SDRF.
