# Slovenia and Slovakia batch (2026-12-02)

The accession ledger in `batch_2026-12-02.tsv` records PRIDE affiliation search hits and the status of each PXD. The 84 hits comprise 34 returned by the Slovenia query and 50 returned by the Slovakia query. Two Slovenia hits were excluded after checking affiliation country, leaving 82 country-confirmed PXDs. Of these, 50 already have corpus annotations and 32 are candidates for this batch.

`raw_entries` counts deposited raw acquisition entries where discernible from the accession-scoped PRIDE file list. An archive can contain more than one acquisition, so one archive entry does not imply one sample. `raw_bytes` is the summed size of those entries and is a prioritisation aid, not a measure of sample count.

The sandbox annotations are review-gated drafts. `pending` in the ledger means an accession remains to be annotated; it is not an exclusion. PXD051985 and PXD052185 are Slovakia sandbox annotations, covering CD8+ T cells and CD19+ B cells respectively. PXD051985: 47 CD8+ T-cell RAW files whose five filename groups match the linked paper cohort counts. Sex is left unavailable for the eight benign donors because the paper does not establish it. The remaining candidates stay pending in the ledger.
