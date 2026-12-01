# PXD003104 stage specific IP sandbox mapping

This directory records source evidence for 12 stage specific immunoprecipitation RAW files. It is **not a reviewed SDRF contribution**.

Each of the 12 small deposited `.msf` search databases was matched to exactly one deposited RAW file through its `FileInfos` table. `stage_ip_run_map.tsv` records the exact filenames, original search input paths, file times, and SHA-256 digests of the downloaded MSF databases. The stage and anti-MMA/anti-DMA antibody targets are decoded from explicit filename tokens and supported by the [PRIDE sample processing protocol](https://www.ebi.ac.uk/pride/archive/projects/PXD003104), which describes stage specific anti-MMA and anti-DMA immunoprecipitation. `project.json` and `files.json` preserve accession-bound PRIDE records.

The six `anti_` runs have MSF RAW file times in November 2014, while the six `_april` runs have times in April 2015. The MSF databases do not state whether the sets are biological replicates, technical repeats, or independently prepared samples. `biological_replicate` is therefore `not established`. The earlier six-run SDRF draft in `scratchpad/PXD003104` failed independent review twice because it omitted the `_april` set and asserted a replicate number. No new SDRF was created from this mapping.
