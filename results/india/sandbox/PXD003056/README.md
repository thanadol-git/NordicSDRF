# PXD003056 sandbox source mapping

This directory records source evidence for a 36-run SWATH-MS annotation draft. It is **not a reviewed SDRF contribution**.

The four PRIDE ZIP files contain nine `.wiff` runs each. Their internal directories encode the four age/fraction groups and replicate coordinates (`replicate_<biological>.<technical>`). The [publication](https://pmc.ncbi.nlm.nih.gov/articles/PMC5397609/) independently reports three biological and three technical replicates per group. `raw_file_map.tsv` lists all 36 exact archive entries and their coordinates. `zip_index.json` records every ZIP entry and the SHA-256 digest of each central directory. The index was obtained with HTTP byte-range requests for the last 65,557 bytes of each PRIDE archive, without downloading spectra. `project.json` and `files.json` are the accession-bound PRIDE records.

Three `.wiff.scan` companions have names that differ from their paired `.wiff` names, although each is in the matching replicate directory. These are flagged in `raw_file_map.tsv`. Verify that those pairs can be read by vendor software before reuse.

`samples.tsv` and `technical.tsv` are the build inputs. The locally built draft is `scratchpad/PXD003056/PXD003056.sdrf.tsv`; it remains outside tracked annotations. Its structure and record reconciliation passed. Offline `parse_sdrf` validation failed twice because its allowed-value check rejected both the generic DIA and SWATH MS acquisition terms; `validation.txt` preserves the second result. The Wistar strain also produced an ontology-cache warning. No independent review was dispatched or gate passed, so the draft must not be treated as approved.
