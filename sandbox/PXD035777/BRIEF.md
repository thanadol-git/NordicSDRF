# PXD035777 sandbox draft

This four-run draft maps the HCT116 and SW480 RAW filenames to the corresponding cell lines. Each deposited Proteome Discoverer MSF points to an original RAW of the same byte length as its paired PRIDE RAW entry. The MSFs support trypsin, oxidation (M), carbamidomethyl (C), and 10 ppm / 0.02 Da search tolerances.

**Status: not validated or approved.** The deposit does not explain whether the A/B suffix identifies gel bands, fractions, or biological replicates. The SDRF therefore uses `not available` for `characteristics[biological replicate]`. The official validator rejects that value because the cell-lines template requires a concrete replicate number. No number should be assigned without a sample key. The MSFs also contain an unmapped `MappingL` search substitution, which this draft does not represent as a chemical modification.

Sources: [PRIDE PXD035777](https://www.ebi.ac.uk/pride/archive/projects/PXD035777), the deposited four MSF files, and the associated publication linked by PRIDE.
