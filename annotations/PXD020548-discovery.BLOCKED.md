# PXD020548-discovery annotation blocked

PXD020548 (Lehtiö et al. 2021, Nat Cancer 2:1224-1242, PMC7612062) holds three groups of runs. Two are annotated: `PXD020548-latestage.sdrf.tsv` (84 DIA runs) and `PXD020548-library.sdrf.tsv` (80 DDA library runs). The third group is blocked: the 144 DIA runs of the early-stage discovery cohort, `MPN-YBLO_LC_20190920_DIA_3hr_P1/P2_<well>.raw`.

A draft `PXD020548-discovery.sdrf.tsv` is kept. It has one row per file, the technical metadata from the RAW headers, placeholder source names taken from the plate wells, and the cohort-level disease `lung carcinoma`. It has not been handed off for review.

## Why blocked

- The file names carry only a plate and well (P1_A01 to P2_H12). They give no sample ID.
- The deposited Spectronaut report `Protein_results_cohort_144.xls` is keyed by file name. Supplementary Table 2 (`Table2-DIAProteomics`) is keyed by the LU sample ID (141 samples). No table links the two.
- The values in the two tables do not match exactly, so the supplementary table comes from a different Spectronaut processing.
- Correlating log intensities across 6,553 shared genes does not give a clean 1:1 assignment. The best hits are about 0.65 to 0.88, the runner-up is often within 0.05, and several files share the same best LU ID (for example LU492 and LU826). The output is in `discovery_map_attempt_correlation.txt` in the scratchpad.
- There are 144 files for 141 tumors. Three files are unexplained (they could be re-injections or QC runs), so it is also unproven that each file is a distinct tumor.
- The per-sample histology is AC 90, SqCC 35, LCNEC 10, LCC 4 and SCLC 2 (Table 1). Without the map, the disease and the study variable (histology or proteome subtype) cannot be assigned to any file.

## Sources checked

- PRIDE v3 project record and files/all (310 entries, all PXD020548).
- Both deposited search outputs.
- The paper's full text (Europe PMC).
- All 18 Source Data workbooks and the Supplementary Tables workbook (40 sheets, through Europe PMC supplementaryFiles).
- The Protocol Exchange / protocols.io protocol pex-1560. Its steps are behind login and JavaScript.
- The RAW headers of all 144 files. These hold the instrument method only, with no sample ID.

## What would unblock it

An authors' run-order or plate-layout sheet that maps each well (P1_A01 to P2_H12) to an LU sample ID, including what the three extra runs are. Alternatively, a Spectronaut report with sample-named runs that also carries the file names.
