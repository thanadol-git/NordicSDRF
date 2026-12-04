# PXD025469 injection map and SDRF source tables

**Status: source tables only; no SDRF was built or approved.** The two deposited Analyst Reporter PDFs provide a `Sample Name`, acquisition time, and `Data File` for each mouse plasma injection. The PRIDE data processing protocol maps the 15 sample numbers to three groups: controls (1, 2, 4, 16, 18), db/db + PBS (6–10), and db/db + DPPIII (11–15). [injection_map.tsv](injection_map.tsv) records those PDF pages and the WIFF file assigned to each sample. [samples.tsv](samples.tsv) and [technical.tsv](technical.tsv) prepare the corresponding SDRF inputs.

The deposited WIFF files each contain multiple injections. `sdrf-tools build` currently requires each unlabelled data file to have one source and rejects this valid many-injections-to-one-WIFF relationship:

```text
build refused: samples.tsv: file 'Mouse_plasma_assay.wiff' is claimed by both 'Sample01' and 'Sample02'
```

The source tables do not include calibration standards or blanks present in the two WIFF files. The internal stable isotope peptide is described in the PRIDE protocol, but its final spike amount per sample is not specified. Group-specific replicate numbers in `samples.tsv` are indexing labels for the five named mice in each group; they are not a claim about technical replication. The paper describes male mice; donor age at plasma collection is not asserted.

Sources: [PRIDE PXD025469](https://www.ebi.ac.uk/pride/archive/projects/PXD025469), deposited `shiga-1.pdf` and `shiga-2.pdf`, and the [associated paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC8167299/).
