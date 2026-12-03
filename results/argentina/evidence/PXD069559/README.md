# PXD069559 evidence triage

Sources: [PRIDE project](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD069559), [PRIDE file list](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD069559/files), and the [published article](https://pmc.ncbi.nlm.nih.gov/articles/PMC12607693/). The JSON snapshots in this directory were refreshed on 2026-12-03 and checked against the accession.

The project describes Echinococcus granulosus EGPE cell fractions and supernatant, human cystic echinococcosis sera used to select reactive proteins, affinity purification, and trypsin digestion. Its processing protocol identifies a Q Exactive top-12 acquisition and 10 ppm/0.05 Da search tolerances. The deposited RAW files are `AM18Filtro.raw` and `AM23Filtro.raw`, each with a matching MSF result.

Neither the project record nor the accessible article text maps `AM18Filtro` and `AM23Filtro` to the parasite intracellular/extracellular fraction, serum selection, or a specific biological source. The project disease dropdown says cystic fibrosis, contrary to its title and protocol; it should not be applied to SDRF samples. The article cites supplementary Table S1 for spectra, but that table could not be retrieved here. A sample/fraction key is required before an SDRF can accurately assign biological metadata.

A PRIDE Globus HTTPS byte-range read of the first 8,388,608 bytes of each deposited MSF supplied the Proteome Discoverer `StudyDefinition` metadata. The `AM18Filtro3.msf` study names one sample `AM18_Filtro`; `AM23Filtro3.msf` names one sample `AM23_Filtro`. Both have empty `<Factors />` and `<FactorValues />` elements. The partial results do not link either run to the intracellular or extracellular fraction. They were inspected locally and are not included in the branch.
