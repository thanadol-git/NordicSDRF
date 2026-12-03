# PXD014588 evidence triage

Sources: [PRIDE project](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD014588) and [PRIDE file list](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD014588/files). The JSON snapshots in this directory were refreshed on 2026-12-03, fetched across six file-list pages, and checked against the accession.

The experiment compares *Escherichia coli* O157:H7 NCTC12900 and *Enterococcus mundtii* CRL35 in pure culture, co-culture, and synthetic mixtures at growth time points T1 and T2, with three independent biological replicates per condition. Proteins were separated by two-dimensional electrophoresis and selected gel spots were analyzed by MALDI-TOF/TOF. PRIDE categorizes 388 files as RAW, mostly `.t2d` spectra named for gel spots (for example `I15_MSMS_...t2d`); it also deposits 57 SEARCH and 57 PEAK files. Some ZIP files are included in PRIDE's RAW category.

The gel-spot coordinates in the `.t2d` filenames are not linked to pure culture, co-culture, synthetic mixture, growth time, or biological replicate in the available project/file metadata. Treating every spectrum as a distinct biological sample would be incorrect: multiple spectra represent one gel spot. A deposited gel map or spot-to-sample key is required to construct the SDRF row topology and biological factors.
