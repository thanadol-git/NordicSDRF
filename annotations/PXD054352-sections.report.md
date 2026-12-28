# PXD054352-sections — annotation report

Status: **REVIEW_PENDING_EXTERNAL**. The producer did not self-review or approve; an independent reviewer runs next.

- SDRF: `annotations/PXD054352-sections.sdrf.tsv`, sha256 `21a8a98b1241f08665b02dbdf3a991db3300b4c4489c09a0375cb47181f97408`
- Evidence manifest: `annotations/PXD054352-sections.evidence.json` (44 claims, schema-check valid, manifest-coverage complete)
- Validation log: `annotations/PXD054352-sections.validation.txt`
- Provenance: `annotations/PXD054352-sections.provenance.json` (annotate entry)
- Built from `scratchpad/PXD054352/sections/` (samples.tsv, technical.tsv) with `sdrf-tools build`; tables written by `scratchpad/PXD054352/scripts/write_tables.py`

## Content

Serial 20 um cryosections of the medial costal diaphragm from four mice (Dia05-Dia08, n = 4), one diaPASEF run per section (Evosep 100 SPD, timsTOF Pro 2); Supplementary Data 1-4, Figs. 1-3.

- Rows: 889; columns: 40
- Templates: ms-proteomics, vertebrates, dia-acquisition (ms-proteomics v2.0.0, others at their spec `latest`)
- Factors: factor value[section number]
- Sources: 844

| animal (characteristics[individual]) | sections | runs |
|---|---|---|
| Dia05 | 198 | 198 |
| Dia06 | 184 | 229 |
| Dia07 | 198 | 198 |
| Dia08 | 264 | 264 |

## Validation (exit codes)

| step | exit |
|---|---|
| parse_sdrf validate-sdrf | 0 |
| sdrf-tools structure | 0 |
| sdrf-tools check | 0 |
| sdrf-tools score | 0 |
| sdrf-tools rules | 0 |
| sdrf-tools reconcile | 0 |
| sdrf-tools schema-check (manifest) | 0 |
| sdrf-tools manifest-coverage | 0 |
| parse_sdrf convert-openms (scratch dir) | 1 |

Notes:
- `parse_sdrf convert-openms` exit 1: OpenMS conversion needs a numeric precursor tolerance; the deposited search (DIA-NN auto mass accuracy / Spectronaut dynamic / no search deposited) records none, so the column is `not available` by design.

## Reserved words

- `not available`: characteristics[cell type], characteristics[sex], comment[precursor mass tolerance]
- `not applicable`: none

## Open items and limitations

- PXD054352 is a multi-experiment deposit (1216 runs: diaphragm cryosections, plate controls, single fibres, myoblast time course, tissue GPF, co-IPs, plus runs of other studies). It is split into eight sibling SDRFs; the PRIDE record-level fields (instrument timsTOF Pro 2, sample-processing text that starts with sciatic nerves) describe only part of it, so reconcile contradictions on other siblings are expected.
- Blocked runs are listed in annotations/PXD054352.BLOCKED.md (blanks, test injections, sciatic-nerve, aged/young NMJ slices, 'Profit_Diaphragm' DDA runs).
- The PhD thesis that the PRIDE protocol cites (L. Schmidt, Univ. Cologne, kups.ub.uni-koeln.de/74364) could not be retrieved (connection refused), and the journal reporting summary PDF is a scan without text; sex of the animals is therefore not available.
- parse_sdrf validate-sdrf was run with ontology checks where the local sdrf-pipelines allows; terms were checked individually with sdrf-tools verify/ols against OLS4.
- The per-section anatomical region (muscle / NMJ / MTJ / tendon) is not deposited per run: the paper defines regions on a normalised, shifted axis after processing, and the file names do not state which end slice 001 is. Only the serial slice number is annotated (characteristics[section number] + factor).
- Dia05-Dia08 are taken as the four biological replicates (n = 4 experiments, one diaphragm strip each); that each strip came from a different mouse is implied by 'different biological replicates' but not stated per prefix.
- Age '3M' is the paper's approximate 'adult (~3 months)'.
- 55 deposited slice runs (incl. 45 Dia06 re-acquisitions) were not in the Table_S1 search; they are annotated like the searched ones.

## SDRF

First 5 of 889 data rows (full file: `annotations/PXD054352-sections.sdrf.tsv`):

```tsv
source name	characteristics[organism]	characteristics[organism part]	characteristics[cell type]	characteristics[biological replicate]	characteristics[disease]	characteristics[material type]	characteristics[developmental stage]	characteristics[strain or breed]	characteristics[sex]	characteristics[age]	characteristics[individual]	characteristics[sampling site]	characteristics[section number]	assay name	technology type	comment[technical replicate]	comment[data file]	comment[sdrf version]	comment[sdrf template]	comment[sdrf template]	comment[sdrf template]	comment[sdrf annotation tool]	comment[proteomics data acquisition method]	comment[instrument]	comment[cleavage agent details]	comment[cleavage agent details]	comment[label]	comment[fraction identifier]	comment[dissociation method]	comment[precursor mass tolerance]	comment[fragment mass tolerance]	comment[reduction reagent]	comment[alkylation reagent]	comment[modification parameters]	comment[ms2 mass analyzer]	comment[scan window lower limit]	comment[scan window upper limit]	comment[isolation window width]	factor value[section number]
Dia05 section 001	Mus musculus	diaphragm	not available	1	normal	tissue	adult	C57BL/6	not available	3M	Dia05	costal diaphragm	1	Dia05_slice_001_S1-A1_2-11-2023_17-12-30_8486.d	proteomic profiling by mass spectrometry	1	Dia05_slice_001_S1-A1_2-11-2023_17-12-30_8486.d.zip	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=vertebrates;VV=v1.1.0	NT=dia-acquisition;VV=v1.1.0	sdrf-annotate v0.1.0	Data-independent acquisition	NT=timsTOF Pro 2;AC=MS:1003230	NT=Lys-C;AC=MS:1001309	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=collision-induced dissociation;AC=MS:1000133	not available	13.6601 ppm	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=time-of-flight;AC=MS:1000084	400	1000	25	1
Dia05 section 002	Mus musculus	diaphragm	not available	1	normal	tissue	adult	C57BL/6	not available	3M	Dia05	costal diaphragm	2	Dia05_slice_002_S1-A2_2-11-2023_18-51-41_8493.d	proteomic profiling by mass spectrometry	1	Dia05_slice_002_S1-A2_2-11-2023_18-51-41_8493.d.zip	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=vertebrates;VV=v1.1.0	NT=dia-acquisition;VV=v1.1.0	sdrf-annotate v0.1.0	Data-independent acquisition	NT=timsTOF Pro 2;AC=MS:1003230	NT=Lys-C;AC=MS:1001309	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=collision-induced dissociation;AC=MS:1000133	not available	13.6601 ppm	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=time-of-flight;AC=MS:1000084	400	1000	25	2
Dia05 section 003	Mus musculus	diaphragm	not available	1	normal	tissue	adult	C57BL/6	not available	3M	Dia05	costal diaphragm	3	Dia05_slice_003_S1-A3_2-12-2023_17-18-00_8588.d	proteomic profiling by mass spectrometry	1	Dia05_slice_003_S1-A3_2-12-2023_17-18-00_8588.d.zip	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=vertebrates;VV=v1.1.0	NT=dia-acquisition;VV=v1.1.0	sdrf-annotate v0.1.0	Data-independent acquisition	NT=timsTOF Pro 2;AC=MS:1003230	NT=Lys-C;AC=MS:1001309	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=collision-induced dissociation;AC=MS:1000133	not available	13.6601 ppm	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=time-of-flight;AC=MS:1000084	400	1000	25	3
Dia05 section 004	Mus musculus	diaphragm	not available	1	normal	tissue	adult	C57BL/6	not available	3M	Dia05	costal diaphragm	4	Dia05_slice_004_S1-A4_2-12-2023_09-16-17_8554.d	proteomic profiling by mass spectrometry	1	Dia05_slice_004_S1-A4_2-12-2023_09-16-17_8554.d.zip	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=vertebrates;VV=v1.1.0	NT=dia-acquisition;VV=v1.1.0	sdrf-annotate v0.1.0	Data-independent acquisition	NT=timsTOF Pro 2;AC=MS:1003230	NT=Lys-C;AC=MS:1001309	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=collision-induced dissociation;AC=MS:1000133	not available	13.6601 ppm	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=time-of-flight;AC=MS:1000084	400	1000	25	4
Dia05 section 005	Mus musculus	diaphragm	not available	1	normal	tissue	adult	C57BL/6	not available	3M	Dia05	costal diaphragm	5	Dia05_slice_005_S1-A5_2-12-2023_20-08-04_8600.d	proteomic profiling by mass spectrometry	1	Dia05_slice_005_S1-A5_2-12-2023_20-08-04_8600.d.zip	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=vertebrates;VV=v1.1.0	NT=dia-acquisition;VV=v1.1.0	sdrf-annotate v0.1.0	Data-independent acquisition	NT=timsTOF Pro 2;AC=MS:1003230	NT=Lys-C;AC=MS:1001309	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=collision-induced dissociation;AC=MS:1000133	not available	13.6601 ppm	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=time-of-flight;AC=MS:1000084	400	1000	25	5
```
