# Slovenia and Slovakia batch (2026-12-02)

The accession ledger in `batch_2026-12-02.tsv` records PRIDE affiliation search hits and the status of each PXD. The 84 hits comprise 34 returned by the Slovenia query and 50 returned by the Slovakia query. Two Slovenia hits were excluded after checking affiliation country, leaving 82 country-confirmed PXDs. Of these, 50 already have corpus annotations and 32 are candidates for this batch.

`raw_entries` counts deposited raw acquisition entries where discernible from the accession-scoped PRIDE file list. An archive can contain more than one acquisition, so one archive entry does not imply one sample. `raw_bytes` is the summed size of those entries and is a prioritisation aid, not a measure of sample count.

The sandbox annotations are review-gated drafts. `pending` in the ledger means an accession remains to be annotated; it is not an exclusion. Eleven candidates have reviewed sandbox annotations: Slovenian PXD001553, PXD002472, PXD025360, PXD037103, PXD035008, PXD059083 and PXD067187; Slovak PXD025411, PXD051985, PXD052185 and PXD081996. PXD035008 maps six wild-type/luxS-deletion Campylobacter RAW files by a deposited CAM key. PXD067187 maps 12 untreated, DMSO, linalool and linalyl acetate Campylobacter RAW files by its deposited CAM key. PXD051985 and PXD052185 cover CD8+ T cells and CD19+ B cells respectively. Sex is left unavailable for the eight PXD051985 benign donors because the paper does not establish it. PXD025411 maps 36 Diplonema files to four medium/oxygen conditions, each with three biological cultures and three technical acquisitions. PXD081996 covers all 36 RAW files in separate total-proteome and TiO2-enriched phosphoproteome SDRFs, each with six biological replicates in three GR24 exposure groups. Both passed independent review. PXD059083 maps all 10 RAW files to 20 light/medium dimethyl channels, including forward/reverse label swaps for GGACU, UUAUU and TNF 3′UTR RNA probes; it passed independent review. The remaining 21 candidates stay pending in the ledger.

PXD053920 remains pending: a deposited workbook maps 46 RAW files to TMTpro channels, but the available PRIDE label ontology lacks the required TMTpro channel terms.

PXD054277 remains pending after two independent review failures. Its deposited workbook maps 12 RAW files to six TMT channels and the RAW headers confirm Orbitrap Eclipse, but the SDRF representation still needs a supported way to distinguish whole-proteome, TiO2 and FeNTA runs without treating different enrichments as technical replicates. The unapproved working draft is retained outside the committed sandbox.

PXD001553 adds 40 reviewed rows across cathepsin K, L and S and E-64 negative-control arms. Each arm has ten RAW files, represented as fractions in terminal-number order. The paper names nine SAX-C18 elution pH values but does not map individual RAW files to pH, so exact pH is not asserted.

PXD070481 remains pending. Its four deposited runs identify a BA5/BG12 by DSBU/DSPU matrix, but the paper identifies the target as pea ascorbate peroxidase while structured PRIDE metadata lists a poplar hybrid; both pea name forms tried in the SDRF failed the NCBITaxon validator. The unapproved draft is retained outside the committed sandbox.

PXD024150 remains pending after independent review found a mismatch between the protocol's six gel bands per lane and eight RAW files per tumor. The deposited mzTab run locations list the files but do not map filename suffixes to gel bands. Its unapproved draft is retained outside the committed sandbox; no fraction identities are asserted in this batch.

Further triage found eight individual mzML files in PXD045481, correcting its initial one-archive count. The paper describes four assays per medium but does not state whether those are independent oocyte pools or repeat acquisitions. PXD080129 deposits a 30-row SDRF, yet every row names the same sample and capacity group despite its protocol describing four embryogenic cell lines; its source-to-line mapping needs more evidence. Both stay pending.

PXD002472 adds 64 reviewed rows from two deposited biological-replicate archives. WT/EG filename prefixes, first/second bioprocess phase, and eight gel bands per sample are mapped from the archives and PRIDE protocol. Shared fragment tolerance is not available because MaxQuant lists both ITMS and FTMS settings without a per-file analyzer map.

PXD071266 has a pre-existing 90-row community SDRF covering every RAW file. The current validator rejects its `characteristics[sample type]` value `study sample`. This batch does not replace that community annotation without a re-annotation decision.

PXD004218 has a clear 15-condition by six-fraction RAW pattern, but several experimental proteases (including legumain and cathepsins) lack matching PSI-MS cleavage-agent terms needed by the current template. PXD078491 has an existing community SDRF; it has not yet been audited. Both remain pending.
