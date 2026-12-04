# Mexico: five smallest eligible PRIDE datasets

Selected by the total deposited `RAW` category bytes after excluding projects already represented in the community corpus or NordicSDRF annotations. PRIDE's category counts converted mzML alongside vendor RAW in PXD002166; those are three duplicate format pairs, not six distinct acquisitions. See `smallest5_batch.tsv` and `selection_summary.json` for the rank and scope.

| PXD | Status | Evidence and remaining limit |
| --- | --- | --- |
| PXD001321 | Blocked | Six DLBCL serum gel-spot RAW files are identifiable by spot number, but PRIDE supplies no patient or pooled-serum key for the spots. No linked publication or sample sheet establishes the biological source behind each file. |
| PXD002166 | Reviewed and approved | Three vendor RAW acquisitions map to native maize 1D gel, native maize 2D spot, and recombinant ZmPrx35 from *E. coli*. The deposited mzML files are conversions of those acquisitions. Independent review passed. |
| PXD024582 | Blocked | Four numeric RAW names (58451, 58452, 59773, 59774) do not map to HCT-116 versus SW-480 or to pulldown/control conditions in PRIDE or the article. The project includes both cell lines but no sample-to-file key. |
| PXD027781 | Sandbox draft | Twenty-seven RAW files are numbered gel sections 2–10 across lanes a/b/c. The paper shows control, day 1, and day 5 lanes in that order. Letter-to-treatment mapping is an inference without an explicit key; the draft also assigns fraction IDs 1–9 although the gel sections are 2–10. Independent review failed on both points. |
| PXD030279 | Sandbox draft | The paper gives a complete five-genotype, two-replicate TMT10 channel map and states the labeled mixture was pooled and fractionated. It does not prove that `GaM_75_Phil.raw`, `GaM_250_Phil.raw`, and `GaM_500_Phil.raw` each contain every channel, nor define their distinct fractions. Independent review failed on that mapping. |

Sources: [PRIDE project API](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD002166), [maize paper](https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2015.00670/full), [beetroot paper](https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2021.714847/full), [chickpea paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC9598084/), and [alpha-satellite paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC9299679/).
