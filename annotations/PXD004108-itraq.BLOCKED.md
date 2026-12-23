# PXD004108 iTRAQ arm

Status: blocked locally. The label-free DIA arm (8 Q Exactive HF runs, Nedd4-1 siRNA knockdown vs Luc control) is annotated separately as `PXD004108-dia.sdrf.tsv`.

The 200 LTQ Orbitrap Velos RAW files are ten iTRAQ 8-plex mixes: cytoplasmic mixes Cyt A-E and nuclear mixes Nuc A-E. Each mix has 10 pooled SCX fractions, plus exclusion-list (`_EL`, `_EL_2nd`) and `_2nd` re-injections. The PRIDE protocol states that channel 113 holds a reference peptide mix in every experiment, and that ratios are "log2(PH/sham)". Nothing reachable assigns partial-hepatectomy or sham liver, or a time point, to channels 114, 115, 116, 117, 118, 119 and 121 of any mix.

Checked:
- Paper (Bachofner et al., Dev Cell 2017, doi:10.1016/j.devcel.2017.07.025, PMID 28890072):
  - Europe PMC has no PMCID and no full text; `supplementaryFiles` returns 404.
  - cell.com returns 403, and the ZORA eprint 145955 is behind bot protection.
  - Only the abstract is available locally.
- Data availability: the only repository Europe PMC links to the article is PXD004108 itself; the other links are MGI and Altmetric.
- Deposit:
  - The ten `interact_*_mascot_p0.prot.xml` files are ProteinProphet output with no reporter-ion values (i-Tracker was used outside TPP).
  - The PRIDE `README.txt` maps files to searches by mix only.
  - The RAW headers carry only the method, folder and sample names (mix and fraction).
  - The merged MGF names follow the RAW names.
  - The Skyline document covers only the DIA arm.
- `sdrf-tools channel-evidence PXD004108` ran on the paper abstract and the PRIDE record. No model gateway is configured, so the answer was written by the agent and verified with `--answer`. Result: 0 verified channel entries and 2 unknowns (`annotations/evidence/PXD004108/channel_map.json`).
- A search-engine summary of the paper mentions sampling before, and 30 min, 6 h and 24 h after, PH or sham. It gives no channel assignment and is not verbatim local evidence, so it was not used. The map was also not inferred from channel order.

Required to unblock: for each of the ten mixes (Cyt A-E, Nuc A-E), the sample in each of channels 114-121, i.e. PH or sham and the time point (and, if known, mouse or pool identity). This could come from the paper's STAR Methods or supplementary tables, or from the authors. Also needed: confirmation that channel 113 is the shared reference pool in every mix.

A reusable draft (1600 rows: everything except the channel conditions) is kept outside `annotations/` in the batch scratchpad (`scratchpad/PXD004108/itraq_blocked_draft/`).
