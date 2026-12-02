# Slovenia and Slovakia batch (2026-12-02)

The accession ledger in `batch_2026-12-02.tsv` records PRIDE affiliation search hits and the status of each PXD. The 84 hits comprise 34 returned by the Slovenia query and 50 returned by the Slovakia query. Two Slovenia hits were excluded after checking affiliation country, leaving 82 country-confirmed PXDs. Of these, 50 already have corpus annotations and 32 are candidates for this batch.

`raw_entries` counts deposited raw acquisition entries where discernible from the accession-scoped PRIDE file list. An archive can contain more than one acquisition, so one archive entry does not imply one sample. `raw_bytes` is the summed size of those entries and is a prioritisation aid, not a measure of sample count.

The sandbox annotations are review-gated drafts. `pending` in the ledger means an accession remains to be annotated; it is not an exclusion. Eight candidates have reviewed sandbox annotations: Slovenian PXD001553, PXD002472, PXD025360, PXD037103, PXD035008 and PXD067187; Slovak PXD051985 and PXD052185. PXD035008 maps six wild-type/luxS-deletion Campylobacter RAW files by a deposited CAM key. PXD067187 maps 12 untreated, DMSO, linalool and linalyl acetate Campylobacter RAW files by its deposited CAM key. PXD051985 and PXD052185 cover CD8+ T cells and CD19+ B cells respectively. Sex is left unavailable for the eight PXD051985 benign donors because the paper does not establish it. The remaining 24 candidates stay pending in the ledger.

PXD054277 remains pending after two independent review failures. Its deposited workbook maps 12 RAW files to six TMT channels and the RAW headers confirm Orbitrap Eclipse, but the SDRF representation still needs a supported way to distinguish whole-proteome, TiO2 and FeNTA runs without treating different enrichments as technical replicates. The unapproved working draft is retained outside the committed sandbox.

PXD001553 adds 40 reviewed rows across cathepsin K, L and S and E-64 negative-control arms. Each arm has ten RAW files, represented as fractions in terminal-number order. The paper names nine SAX-C18 elution pH values but does not map individual RAW files to pH, so exact pH is not asserted.

PXD070481 remains pending. Its four deposited runs identify a BA5/BG12 by DSBU/DSPU matrix, but the paper identifies the target as pea ascorbate peroxidase while structured PRIDE metadata lists a poplar hybrid; both pea name forms tried in the SDRF failed the NCBITaxon validator. The unapproved draft is retained outside the committed sandbox.

PXD002472 adds 64 reviewed rows from two deposited biological-replicate archives. WT/EG filename prefixes, first/second bioprocess phase, and eight gel bands per sample are mapped from the archives and PRIDE protocol. Shared fragment tolerance is not available because MaxQuant lists both ITMS and FTMS settings without a per-file analyzer map.
