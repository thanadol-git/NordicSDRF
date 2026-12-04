# PXD021040 partial sandbox draft

**Status: not approved.** This two-row draft covers only `Acrolein_0.raw` and `Acrolein_500_24h.raw`. The [paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC7939480/) supports a 24-hour comparison of HEK293-derived proHPSE-rich fraction without or with 500 µM acrolein. The deposited mzIdentML lists those two RAWs and also `Acrolein_40_3h.raw` and `Acrolein_40_24h.raw`; the paper does not key the latter two to the described LC-MS preparation.

The official `ms-proteomics`, `human`, and `cell-lines` validator exits 0 with two treatment ontology warnings. `sdrf-tools check --offline` is clean. Two independent review rounds failed: the first identified missing search modifications and an incorrect disease value, which were corrected in the source tables; the second found that the N-terminal acrolein +38 Da variable search modification remains unrepresented. Unimod 207 matches the mass and composition but lists lysine specificity, so it must not be assigned to an N-terminal modification. This draft must not be moved to `annotations/` until that modification is encoded accurately and a fresh independent review passes.

Sources: [PRIDE PXD021040](https://www.ebi.ac.uk/pride/archive/projects/PXD021040), deposited `ProHeparanase_Acrolein.mzid.gz`, and the paper above.
