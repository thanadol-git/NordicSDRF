# PXD002608 gel and spectrum sandbox mapping

This is a source inventory for all 26 PRIDE RAW-classified gel spot spectra. It is **not a reviewed SDRF contribution**.

`raw_spectrum_map.tsv` parses the exact deposited `ppw_*.txt` filenames into their `C`, `E`, `F`, or `A` prefix, spot number, and numeric suffix. `gel_image_evidence.json` identifies the deposited gel TIFF by URL, byte length, and SHA-256 digest. Visual inspection of that image shows `CHL` and `HL` spot labels, but no legend linking those labels to the spectrum filename prefixes. `project.json` and `files.json` preserve accession-bound PRIDE records.

The [publication](https://pubmed.ncbi.nlm.nih.gov/27058960/) describes the liver heat-stress experiment, but no available key links individual spectrum filenames to fish or pools, exposure groups, or the pictured gel spots. A 26-row SDRF draft in `scratchpad/PXD002608` passed machine validation but failed independent review twice for that missing biological mapping. The sandbox table keeps those fields `not mapped`; it must not be used as an approved annotation.
