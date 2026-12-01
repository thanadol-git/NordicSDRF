# PXD001097 sandbox source mapping

This directory records the 15 deposited RAW fractions and their entries in the deposited `MultiConsensus.pep.xml` search export. It is **not a reviewed SDRF contribution**.

`fraction_search_map.tsv` reconciles all 15 `msms_run_summary` entries with the accession-bound PRIDE RAW list. The export's fraction 14 run is named `IITB_B_sub_cur_14-01.msf`, while the deposited RAW file is `IITB_B_sub_cur_14.raw`; this is an explicit basename discrepancy, so the table flags it. `search_export_evidence.json` records the size and SHA-256 digest of the inspected export. `project.json` and `files.json` preserve PRIDE records.

The search export confirms iTRAQ 4-plex peptide modifications and the 15 fraction identifiers. It does not contain a treatment-to-reporter-channel key. Its original path contains `Totarol`, while the fraction filenames contain `cur`; those strings do not establish which treatment occupies each channel. No SDRF was created without that key.
