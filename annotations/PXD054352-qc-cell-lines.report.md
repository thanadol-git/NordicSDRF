# PXD054352-qc-cell-lines — annotation report

Status: **REVIEW_PENDING_EXTERNAL**. The producer did not self-review or approve; an independent reviewer runs next.

- SDRF: `annotations/PXD054352-qc-cell-lines.sdrf.tsv`, sha256 `238537e02eedd95f5f380e889af2d598df750439947401eca52234ed0e6282ab`
- Evidence manifest: `annotations/PXD054352-qc-cell-lines.evidence.json` (42 claims, schema-check valid, manifest-coverage complete)
- Validation log: `annotations/PXD054352-qc-cell-lines.validation.txt`
- Provenance: `annotations/PXD054352-qc-cell-lines.provenance.json` (annotate entry)
- Built from `scratchpad/PXD054352/qc-cell-lines/` (samples.tsv, technical.tsv) with `sdrf-tools build`; tables written by `scratchpad/PXD054352/scripts/write_tables.py`

## Content

HEK293T plate-control lysate (one column per 96-well section plate) and HeLa LC-MS performance standards, same diaPASEF method as the sections (SI Fig. S1H).

- Rows: 87; columns: 40
- Templates: ms-proteomics, human, cell-lines, dia-acquisition (ms-proteomics v2.0.0, others at their spec `latest`)
- Factors: factor value[cell line]
- Sources: 2

| source name | rows |
|---|---|
| HEK293T protein lysate (plate control) | 80 |
| HeLa cell lysate (LC-MS performance control) | 7 |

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

- `not available`: characteristics[age], characteristics[cell type], characteristics[developmental stage], comment[fragment mass tolerance], comment[modification parameters], comment[precursor mass tolerance]
- `not applicable`: none

## Open items and limitations

- PXD054352 is a multi-experiment deposit (1216 runs: diaphragm cryosections, plate controls, single fibres, myoblast time course, tissue GPF, co-IPs, plus runs of other studies). It is split into eight sibling SDRFs; the PRIDE record-level fields (instrument timsTOF Pro 2, sample-processing text that starts with sciatic nerves) describe only part of it, so reconcile contradictions on other siblings are expected.
- Blocked runs are listed in annotations/PXD054352.BLOCKED.md (blanks, test injections, sciatic-nerve, aged/young NMJ slices, 'Profit_Diaphragm' DDA runs).
- The PhD thesis that the PRIDE protocol cites (L. Schmidt, Univ. Cologne, kups.ub.uni-koeln.de/74364) could not be retrieved (connection refused), and the journal reporting summary PDF is a scan without text; sex of the animals is therefore not available.
- parse_sdrf validate-sdrf was run with ontology checks where the local sdrf-pipelines allows; terms were checked individually with sdrf-tools verify/ols against OLS4.
- SI Fig. S1H calls the per-plate control 'HeLa cell lysates' while the Methods and file names say HEK293T; the file names (Dia0N_HEK_NN) and Methods are followed.
- No search of these QC runs is deposited, so modifications and tolerances are not available.
- hela50 / hela100 suffixes are not explained (probably loaded amount); kept only in the assay name. Hela01-03 (run numbers 18038-18040) were acquired in a later batch than the diaphragm plates.

## SDRF

First 5 of 87 data rows (full file: `annotations/PXD054352-qc-cell-lines.sdrf.tsv`):

```tsv
source name	characteristics[organism]	characteristics[organism part]	characteristics[cell type]	characteristics[biological replicate]	characteristics[disease]	characteristics[material type]	characteristics[age]	characteristics[sex]	characteristics[developmental stage]	characteristics[cell line]	characteristics[cellosaurus accession]	characteristics[cellosaurus name]	assay name	technology type	comment[technical replicate]	comment[data file]	comment[sdrf version]	comment[sdrf template]	comment[sdrf template]	comment[sdrf template]	comment[sdrf template]	comment[sdrf annotation tool]	comment[proteomics data acquisition method]	comment[instrument]	comment[cleavage agent details]	comment[cleavage agent details]	comment[label]	comment[fraction identifier]	comment[dissociation method]	comment[precursor mass tolerance]	comment[fragment mass tolerance]	comment[reduction reagent]	comment[alkylation reagent]	comment[modification parameters]	comment[ms2 mass analyzer]	comment[scan window lower limit]	comment[scan window upper limit]	comment[isolation window width]	factor value[cell line]
HEK293T protein lysate (plate control)	Homo sapiens	kidney	not available	1	normal	cell line	not available	female	not available	HEK293T	CVCL_0063	HEK293T	Dia05_HEK_03_S1-C6_2-10-2023_15-39-42_8378.d	proteomic profiling by mass spectrometry	1	Dia05_HEK_03_S1-C6_2-10-2023_15-39-42_8378.d.zip	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=human;VV=v1.1.0	NT=cell-lines;VV=v1.1.0	NT=dia-acquisition;VV=v1.1.0	sdrf-annotate v0.1.0	Data-independent acquisition	NT=timsTOF Pro 2;AC=MS:1003230	NT=Lys-C;AC=MS:1001309	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=collision-induced dissociation;AC=MS:1000133	not available	not available	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	not available	NT=time-of-flight;AC=MS:1000084	400	1000	25	HEK293T
HEK293T protein lysate (plate control)	Homo sapiens	kidney	not available	1	normal	cell line	not available	female	not available	HEK293T	CVCL_0063	HEK293T	Dia05_HEK_09_S2-A6_2-10-2023_16-24-28_8381.d	proteomic profiling by mass spectrometry	2	Dia05_HEK_09_S2-A6_2-10-2023_16-24-28_8381.d.zip	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=human;VV=v1.1.0	NT=cell-lines;VV=v1.1.0	NT=dia-acquisition;VV=v1.1.0	sdrf-annotate v0.1.0	Data-independent acquisition	NT=timsTOF Pro 2;AC=MS:1003230	NT=Lys-C;AC=MS:1001309	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=collision-induced dissociation;AC=MS:1000133	not available	not available	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	not available	NT=time-of-flight;AC=MS:1000084	400	1000	25	HEK293T
HEK293T protein lysate (plate control)	Homo sapiens	kidney	not available	1	normal	cell line	not available	female	not available	HEK293T	CVCL_0063	HEK293T	Dia05_HEK_14_S2-F6_2-10-2023_18-46-10_8391.d	proteomic profiling by mass spectrometry	3	Dia05_HEK_14_S2-F6_2-10-2023_18-46-10_8391.d.zip	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=human;VV=v1.1.0	NT=cell-lines;VV=v1.1.0	NT=dia-acquisition;VV=v1.1.0	sdrf-annotate v0.1.0	Data-independent acquisition	NT=timsTOF Pro 2;AC=MS:1003230	NT=Lys-C;AC=MS:1001309	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=collision-induced dissociation;AC=MS:1000133	not available	not available	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	not available	NT=time-of-flight;AC=MS:1000084	400	1000	25	HEK293T
HEK293T protein lysate (plate control)	Homo sapiens	kidney	not available	1	normal	cell line	not available	female	not available	HEK293T	CVCL_0063	HEK293T	Dia05_HEK_13_S2-E6_2-10-2023_20-11-12_8397.d	proteomic profiling by mass spectrometry	4	Dia05_HEK_13_S2-E6_2-10-2023_20-11-12_8397.d.zip	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=human;VV=v1.1.0	NT=cell-lines;VV=v1.1.0	NT=dia-acquisition;VV=v1.1.0	sdrf-annotate v0.1.0	Data-independent acquisition	NT=timsTOF Pro 2;AC=MS:1003230	NT=Lys-C;AC=MS:1001309	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=collision-induced dissociation;AC=MS:1000133	not available	not available	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	not available	NT=time-of-flight;AC=MS:1000084	400	1000	25	HEK293T
HEK293T protein lysate (plate control)	Homo sapiens	kidney	not available	1	normal	cell line	not available	female	not available	HEK293T	CVCL_0063	HEK293T	Dia05_HEK_01_S1-A6_2-11-2023_08-56-36_8451.d	proteomic profiling by mass spectrometry	5	Dia05_HEK_01_S1-A6_2-11-2023_08-56-36_8451.d.zip	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=human;VV=v1.1.0	NT=cell-lines;VV=v1.1.0	NT=dia-acquisition;VV=v1.1.0	sdrf-annotate v0.1.0	Data-independent acquisition	NT=timsTOF Pro 2;AC=MS:1003230	NT=Lys-C;AC=MS:1001309	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=collision-induced dissociation;AC=MS:1000133	not available	not available	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	not available	NT=time-of-flight;AC=MS:1000084	400	1000	25	HEK293T
```
