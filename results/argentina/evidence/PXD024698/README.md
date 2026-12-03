# PXD024698 evidence triage

Sources: [PRIDE project](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD024698), [PRIDE file list](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD024698/files), and the [published study](https://doi.org/10.1007/s00425-021-03633-0). The JSON snapshots in this directory were refreshed on 2026-12-03 and checked against the accession.

The experiment studies maize silk protein changes after *Trichoderma atroviride* root colonization and *Fusarium verticillioides* challenge. Its protocol records trypsin digestion and Q Exactive HCD analysis, and its processing text discusses three biological replicates per condition. PRIDE deposits twelve RAW files, `VC05.raw` through `VC16.raw`, with per-run `.pdResult` and `.pdResultView` files.

The available record does not map each VC run to the treatment combinations or show which three files form each biological group. Consecutive filenames alone are insufficient to establish the four groups. A run-to-treatment key is required before assigning factor values.

The PRIDE Globus HTTPS mirror subsequently supplied `VC05.pdResultView` (2,097,152 bytes; SHA-1 `1493c183968b0008ea764672021863a9388a08b6`) and `LFQ_Campos.pdResultView` (21,590,016 bytes; SHA-1 `efd35ce9a9e5446e7b9628d466ae30af2d87c456`), each matching the deposited file list. Both are SQLite view databases. Their `ReportInfo`, `SettingsOwner`, and `SettingsValues` tables describe display settings; the latter contains no VC run-to-treatment key. The underlying `LFQ_Campos.pdResult` is 3,901,669,376 bytes and was not retrieved. The view binaries were omitted from the branch after recording these findings and checksums. The treatment mapping remains unknown.

A byte-range read of the first 8,388,608 bytes of the deposited `LFQ_Campos.pdResult` exposed a Proteome Discoverer `StudyDefinition` naming twelve distinct samples, `VC05` through `VC16`. Its `<Factors />` element is empty and its per-sample `<FactorValues />` elements are empty. This confirms the sample identifiers but gives no *Trichoderma* or *Fusarium* treatment assignment. The partial result was inspected locally and is not included in the branch.
