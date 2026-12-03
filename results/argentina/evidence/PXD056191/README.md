# PXD056191 evidence triage

Sources: [PRIDE project](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD056191), [PRIDE file list](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD056191/files), and [published article](https://pmc.ncbi.nlm.nih.gov/articles/PMC11762295/). The JSON snapshots in this directory were refreshed on 2026-12-03 and checked against the accession.

The study compares *Trichoderma harzianum* secretomes from culture medium (CM) and aqueous filtrate (AF), with duplicate samples. PRIDE deposits four RAW files (`2M.raw`, `F1.raw`, `F2.raw`, `FC01.raw`) and a small search CSV for each. Neither the project record, file list, nor article identifies which RAW belongs to CM or AF. The article gives Q Exactive HF, top-20 precursor selection, and Mascot search tolerances and modifications, but does not name the digestion enzyme.

An SDRF needs the RAW-to-sample key and digestion evidence. The four search CSVs are candidates for resolving the sample key; attempts to download them through PRIDE HTTPS timed out and the official streaming endpoint returned HTTP 500 on 2026-12-03. No biological group was inferred from a filename abbreviation.
