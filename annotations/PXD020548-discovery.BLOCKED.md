# PXD020548-discovery annotation blocked

PXD020548 (Lehtiö et al. 2021, Nat Cancer 2:1224-1242, PMC7612062) holds three groups of runs:

- `PXD020548-latestage.sdrf.tsv`: 84 DIA runs, annotated.
- `PXD020548-library.sdrf.tsv`: 80 DDA library runs, annotated.
- The 144 DIA runs of the early-stage discovery cohort (`MPN-YBLO_LC_20190920_DIA_3hr_P1/P2_<well>.raw`): blocked.

A draft `PXD020548-discovery.sdrf.tsv` is kept. It has:

- one row per file;
- the technical metadata from the RAW headers;
- placeholder source names taken from the plate wells;
- the cohort-level disease `lung carcinoma`.

It has no factor value column, because no study variable can be given to any file. It has not been handed off for review.

## Why blocked

- **No sample ID in the file names.** The names carry only a plate and well (P1_A01 to P2_H12).
- **No table links file to sample.** The deposited Spectronaut report `Protein_results_cohort_144.xls` is keyed by file name. Supplementary Table 2 (`Table2-DIAProteomics`, 141 LU IDs) is keyed by sample.
- **The values come from different processings.** Exact-value overlap between the two tables is at most 0.3% per sample.
- **File and tumour counts differ.** There are 144 files for 141 tumours.
- **Nothing can be assigned per file without a map.** Table 1 gives histology (AC 90, SqCC 35, LCNEC 10, LCC 4, SCLC 2), proteome subtype, stage and sex per LU ID. None of these can go on a file.

## Reconstruction attempt (2026-12-29)

The map was reconstructed from the two result tables. The gather-context design order allows this as "reconstruction from result tables", but only once it has been cross-checked.

**Method.** Log2 MS1 quantities were centred per gene. For each LU ID, the Pearson r was computed over the genes that LU column quantifies. The output is in `PXD020548-discovery.candidate-map.tsv`.

**What looks right:**

- Every one of the 141 LU IDs has a reciprocal best file.
- r median 0.46.
- The margin between best and runner-up is at least 0.04, with a median of 0.27.
- z is at least 3.5.
- PG.Quantity gives the same file for 139 of 141 IDs.
- Three files match no LU ID: P1_B01, P1_D08 and P2_C12.

**Why it is not used in the SDRF:**

- **Sex.** Table 2 detects EIF1AY in 0 of 75 female and 56 of 66 male samples. Yet 8 of the 75 files mapped to female patients have male-level EIF1AY (log2 ≥ 12.5; the detected-male range is 13.5 ± 0.7). These are either mapping errors or quantification artefacts, and nothing available tells which.
- **Histology.** 11 of the 125 AC/SqCC files show the other histology's KRT5/NAPSA balance.
- **The three extra runs are unexplained.**

Writing per-file histology or subtype from this map would assert sample identities that the evidence does not settle.

## What would unblock it

Either of these, from the authors:

- a run-order or plate-layout sheet that maps each well (P1_A01 to P2_H12) to an LU sample ID and says what P1_B01, P1_D08 and P2_C12 are;
- confirmation of the candidate map.

With either, `characteristics[disease]` and `factor value[disease]` (WHO2015 histology), plus the proteome subtype, could be written per file from Table 1. Clinical columns would also need the clinical-metadata template.
