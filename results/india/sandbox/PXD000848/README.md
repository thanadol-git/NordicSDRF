# PXD000848 converted file sandbox mapping

This is a source inventory for the seven PRIDE files classified as RAW. It is **not a reviewed SDRF contribution**.

`conversion_file_map.tsv` groups the converted mzML/mzData files by the explicit grade and compartment tokens in their filenames. The first 200 KiB of each mzML file was inspected for its `sourceFile` name; the grade IV mzData header has an empty `sampleName`. File header digests are recorded in the table. `search_header_evidence.json` records the search export headers inspected, including all eight original search run names in the complete grade IV membrane `.pep.xml`. The other three `.pep.xml` files were sampled at their first 200 KiB, so their observed run counts are not asserted as totals. `project.json` and `files.json` preserve accession-bound PRIDE records.

No vendor RAW file is deposited. The converted headers do not give an iTRAQ reporter channel to tumor/control or grade mapping. The grade IV search export's eight runs are also not individually linked to its single deposited mzData conversion. A related [grade IV membrane paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC3433906/) gives a channel mapping for its own experiment, but equivalence to this chromosome 12 deposit is unverified. No SDRF was created from these incomplete links.
