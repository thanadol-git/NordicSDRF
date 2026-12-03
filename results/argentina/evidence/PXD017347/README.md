# PXD017347 evidence triage

Sources: [PRIDE project](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD017347), [PRIDE file list](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD017347/files), and the [published article](https://www.frontiersin.org/journals/synaptic-neuroscience/articles/10.3389/fnsyn.2020.00028/full). The JSON snapshots in this directory were refreshed on 2026-12-03 and checked against the accession.

The article describes nine peptide samples: three Mock controls and two co-immunoprecipitation replicates for each of three pooled rat hippocampus sources. The samples were labeled with TMT10plex and fractionated. PRIDE deposits three `TMT_fr` RAW files and one additional `1out10_R1.raw`. The article names the biological samples, but does not assign TMT reporter channels to them or establish whether the unplexed RAW is a separate sample or QC run.

PRIDE also deposits a 1,086-byte `metadata.csv`, a likely location for the channel map, plus peptides and proteins tables. `metadata.csv` could not be fetched: PRIDE HTTPS timed out, the public S3 endpoint timed out, and the official streaming endpoint returned HTTP 500 on 2026-12-03. No TMT channel identities or biological sample assignments were inferred from the RAW names. An SDRF requires the deposited channel map and the role of `1out10_R1.raw`.
