# PXD024698 evidence triage

Sources: [PRIDE project](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD024698), [PRIDE file list](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD024698/files), and the [published study](https://doi.org/10.1007/s00425-021-03633-0). The JSON snapshots in this directory were refreshed on 2026-12-03 and checked against the accession.

The experiment studies maize silk protein changes after *Trichoderma atroviride* root colonization and *Fusarium verticillioides* challenge. Its protocol records trypsin digestion and Q Exactive HCD analysis, and its processing text discusses three biological replicates per condition. PRIDE deposits twelve RAW files, `VC05.raw` through `VC16.raw`, with per-run `.pdResult` and `.pdResultView` files.

The available record does not map each VC run to the treatment combinations or show which three files form each biological group. Consecutive filenames alone are insufficient to establish the four groups. The deposited per-run or LFQ Proteome Discoverer results may contain the sample grouping, but they are not currently retrievable through PRIDE's file hosts from this task. A run-to-treatment key is required before assigning factor values.
