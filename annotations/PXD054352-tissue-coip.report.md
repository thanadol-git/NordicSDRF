# PXD054352-tissue-coip — annotation report

Status: **REVIEW_PENDING_EXTERNAL**. The producer did not self-review or approve; an independent reviewer runs next.

- SDRF: `annotations/PXD054352-tissue-coip.sdrf.tsv`, sha256 `e02542d3021be906369d6f916d0cf2e752556c3385c72238f65fd32203144f6d`
- Evidence manifest: `annotations/PXD054352-tissue-coip.evidence.json` (37 claims, schema-check valid, manifest-coverage complete)
- Validation log: `annotations/PXD054352-tissue-coip.validation.txt`
- Provenance: `annotations/PXD054352-tissue-coip.provenance.json` (annotate entry)
- Built from `scratchpad/PXD054352/tissue-coip/` (samples.tsv, technical.tsv) with `sdrf-tools build`; tables written by `scratchpad/PXD054352/scripts/write_tables.py`

## Content

Endogenous anti-FXYD6 vs control IP from mouse brain and diaphragm lysates, DIA on Orbitrap Eclipse (Fig. 5F/G, Supplementary Data 6).

- Rows: 12; columns: 38
- Templates: ms-proteomics, vertebrates, dia-acquisition (ms-proteomics v2.0.0, others at their spec `latest`)
- Factors: factor value[organism part], factor value[sample group]
- Sources: 4

| source name | rows |
|---|---|
| brain lysate anti-FXYD6 immunoprecipitation | 3 |
| brain lysate control immunoprecipitation | 3 |
| diaphragm lysate anti-FXYD6 immunoprecipitation | 3 |
| diaphragm lysate control immunoprecipitation | 3 |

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
| parse_sdrf convert-openms (scratch dir) | 0 |

## Reserved words

- `not available`: characteristics[cell type], characteristics[sex]
- `not applicable`: none

## Open items and limitations

- PXD054352 is a multi-experiment deposit (1216 runs: diaphragm cryosections, plate controls, single fibres, myoblast time course, tissue GPF, co-IPs, plus runs of other studies). It is split into eight sibling SDRFs; the PRIDE record-level fields (instrument timsTOF Pro 2, sample-processing text that starts with sciatic nerves) describe only part of it, so reconcile contradictions on other siblings are expected.
- Blocked runs are listed in annotations/PXD054352.BLOCKED.md (blanks, test injections, sciatic-nerve, aged/young NMJ slices, 'Profit_Diaphragm' DDA runs).
- The PhD thesis that the PRIDE protocol cites (L. Schmidt, Univ. Cologne, kups.ub.uni-koeln.de/74364) could not be retrieved (connection refused), and the journal reporting summary PDF is a scan without text; sex of the animals is therefore not available.
- parse_sdrf validate-sdrf was run with ontology checks where the local sdrf-pipelines allows; terms were checked individually with sdrf-tools verify/ols against OLS4.
- The search (Fig5FG DIA-NN) also includes EDL and soleus IPs that are not deposited.
- Replicates 01-03 per tissue/IP are treated as technical (same tissue lysate); independent animals are not evidenced.

## SDRF

```tsv
source name	characteristics[organism]	characteristics[organism part]	characteristics[cell type]	characteristics[biological replicate]	characteristics[disease]	characteristics[material type]	characteristics[enrichment process]	characteristics[developmental stage]	characteristics[strain or breed]	characteristics[sex]	characteristics[sample group]	assay name	technology type	comment[technical replicate]	comment[data file]	comment[sdrf version]	comment[sdrf template]	comment[sdrf template]	comment[sdrf template]	comment[sdrf annotation tool]	comment[proteomics data acquisition method]	comment[instrument]	comment[cleavage agent details]	comment[cleavage agent details]	comment[label]	comment[fraction identifier]	comment[dissociation method]	comment[collision energy]	comment[precursor mass tolerance]	comment[fragment mass tolerance]	comment[reduction reagent]	comment[alkylation reagent]	comment[modification parameters]	comment[ms2 mass analyzer]	comment[isolation window width]	factor value[organism part]	factor value[sample group]
brain lysate anti-FXYD6 immunoprecipitation	Mus musculus	brain	not available	1	normal	tissue	immunoprecipitation	adult	C57BL/6	not available	anti-FXYD6 immunoprecipitation	20250914_E1_NE_FXYD6_IP_Brain_01	proteomic profiling by mass spectrometry	1	20250914_E1_NE_FXYD6_IP_Brain_01.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=vertebrates;VV=v1.1.0	NT=dia-acquisition;VV=v1.1.0	sdrf-annotate v0.1.0	Data-independent acquisition	NT=Orbitrap Eclipse;AC=MS:1003029	NT=Lys-C;AC=MS:1001309	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	20 ppm	10 ppm	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=orbitrap;AC=MS:1000484	20	brain	anti-FXYD6 immunoprecipitation
brain lysate anti-FXYD6 immunoprecipitation	Mus musculus	brain	not available	1	normal	tissue	immunoprecipitation	adult	C57BL/6	not available	anti-FXYD6 immunoprecipitation	20250914_E1_NE_FXYD6_IP_Brain_02	proteomic profiling by mass spectrometry	2	20250914_E1_NE_FXYD6_IP_Brain_02.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=vertebrates;VV=v1.1.0	NT=dia-acquisition;VV=v1.1.0	sdrf-annotate v0.1.0	Data-independent acquisition	NT=Orbitrap Eclipse;AC=MS:1003029	NT=Lys-C;AC=MS:1001309	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	20 ppm	10 ppm	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=orbitrap;AC=MS:1000484	20	brain	anti-FXYD6 immunoprecipitation
brain lysate anti-FXYD6 immunoprecipitation	Mus musculus	brain	not available	1	normal	tissue	immunoprecipitation	adult	C57BL/6	not available	anti-FXYD6 immunoprecipitation	20250914_E1_NE_FXYD6_IP_Brain_03	proteomic profiling by mass spectrometry	3	20250914_E1_NE_FXYD6_IP_Brain_03.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=vertebrates;VV=v1.1.0	NT=dia-acquisition;VV=v1.1.0	sdrf-annotate v0.1.0	Data-independent acquisition	NT=Orbitrap Eclipse;AC=MS:1003029	NT=Lys-C;AC=MS:1001309	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	20 ppm	10 ppm	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=orbitrap;AC=MS:1000484	20	brain	anti-FXYD6 immunoprecipitation
brain lysate control immunoprecipitation	Mus musculus	brain	not available	1	normal	tissue	immunoprecipitation	adult	C57BL/6	not available	control immunoprecipitation	20250914_E1_NE_FXYD6_IP_ctrl_Brain_01	proteomic profiling by mass spectrometry	1	20250914_E1_NE_FXYD6_IP_ctrl_Brain_01.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=vertebrates;VV=v1.1.0	NT=dia-acquisition;VV=v1.1.0	sdrf-annotate v0.1.0	Data-independent acquisition	NT=Orbitrap Eclipse;AC=MS:1003029	NT=Lys-C;AC=MS:1001309	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	20 ppm	10 ppm	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=orbitrap;AC=MS:1000484	20	brain	control immunoprecipitation
brain lysate control immunoprecipitation	Mus musculus	brain	not available	1	normal	tissue	immunoprecipitation	adult	C57BL/6	not available	control immunoprecipitation	20250914_E1_NE_FXYD6_IP_ctrl_Brain_02	proteomic profiling by mass spectrometry	2	20250914_E1_NE_FXYD6_IP_ctrl_Brain_02.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=vertebrates;VV=v1.1.0	NT=dia-acquisition;VV=v1.1.0	sdrf-annotate v0.1.0	Data-independent acquisition	NT=Orbitrap Eclipse;AC=MS:1003029	NT=Lys-C;AC=MS:1001309	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	20 ppm	10 ppm	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=orbitrap;AC=MS:1000484	20	brain	control immunoprecipitation
brain lysate control immunoprecipitation	Mus musculus	brain	not available	1	normal	tissue	immunoprecipitation	adult	C57BL/6	not available	control immunoprecipitation	20250914_E1_NE_FXYD6_IP_ctrl_Brain_03	proteomic profiling by mass spectrometry	3	20250914_E1_NE_FXYD6_IP_ctrl_Brain_03.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=vertebrates;VV=v1.1.0	NT=dia-acquisition;VV=v1.1.0	sdrf-annotate v0.1.0	Data-independent acquisition	NT=Orbitrap Eclipse;AC=MS:1003029	NT=Lys-C;AC=MS:1001309	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	20 ppm	10 ppm	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=orbitrap;AC=MS:1000484	20	brain	control immunoprecipitation
diaphragm lysate anti-FXYD6 immunoprecipitation	Mus musculus	diaphragm	not available	1	normal	tissue	immunoprecipitation	adult	C57BL/6	not available	anti-FXYD6 immunoprecipitation	20250914_E1_NE_FXYD6_IP_Diaph_01	proteomic profiling by mass spectrometry	1	20250914_E1_NE_FXYD6_IP_Diaph_01.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=vertebrates;VV=v1.1.0	NT=dia-acquisition;VV=v1.1.0	sdrf-annotate v0.1.0	Data-independent acquisition	NT=Orbitrap Eclipse;AC=MS:1003029	NT=Lys-C;AC=MS:1001309	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	20 ppm	10 ppm	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=orbitrap;AC=MS:1000484	20	diaphragm	anti-FXYD6 immunoprecipitation
diaphragm lysate anti-FXYD6 immunoprecipitation	Mus musculus	diaphragm	not available	1	normal	tissue	immunoprecipitation	adult	C57BL/6	not available	anti-FXYD6 immunoprecipitation	20250914_E1_NE_FXYD6_IP_Diaph_02	proteomic profiling by mass spectrometry	2	20250914_E1_NE_FXYD6_IP_Diaph_02.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=vertebrates;VV=v1.1.0	NT=dia-acquisition;VV=v1.1.0	sdrf-annotate v0.1.0	Data-independent acquisition	NT=Orbitrap Eclipse;AC=MS:1003029	NT=Lys-C;AC=MS:1001309	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	20 ppm	10 ppm	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=orbitrap;AC=MS:1000484	20	diaphragm	anti-FXYD6 immunoprecipitation
diaphragm lysate anti-FXYD6 immunoprecipitation	Mus musculus	diaphragm	not available	1	normal	tissue	immunoprecipitation	adult	C57BL/6	not available	anti-FXYD6 immunoprecipitation	20250914_E1_NE_FXYD6_IP_Diaph_03	proteomic profiling by mass spectrometry	3	20250914_E1_NE_FXYD6_IP_Diaph_03.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=vertebrates;VV=v1.1.0	NT=dia-acquisition;VV=v1.1.0	sdrf-annotate v0.1.0	Data-independent acquisition	NT=Orbitrap Eclipse;AC=MS:1003029	NT=Lys-C;AC=MS:1001309	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	20 ppm	10 ppm	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=orbitrap;AC=MS:1000484	20	diaphragm	anti-FXYD6 immunoprecipitation
diaphragm lysate control immunoprecipitation	Mus musculus	diaphragm	not available	1	normal	tissue	immunoprecipitation	adult	C57BL/6	not available	control immunoprecipitation	20250914_E1_NE_FXYD6_IP_ctrl_Diaph_01	proteomic profiling by mass spectrometry	1	20250914_E1_NE_FXYD6_IP_ctrl_Diaph_01.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=vertebrates;VV=v1.1.0	NT=dia-acquisition;VV=v1.1.0	sdrf-annotate v0.1.0	Data-independent acquisition	NT=Orbitrap Eclipse;AC=MS:1003029	NT=Lys-C;AC=MS:1001309	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	20 ppm	10 ppm	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=orbitrap;AC=MS:1000484	20	diaphragm	control immunoprecipitation
diaphragm lysate control immunoprecipitation	Mus musculus	diaphragm	not available	1	normal	tissue	immunoprecipitation	adult	C57BL/6	not available	control immunoprecipitation	20250914_E1_NE_FXYD6_IP_ctrl_Diaph_02	proteomic profiling by mass spectrometry	2	20250914_E1_NE_FXYD6_IP_ctrl_Diaph_02.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=vertebrates;VV=v1.1.0	NT=dia-acquisition;VV=v1.1.0	sdrf-annotate v0.1.0	Data-independent acquisition	NT=Orbitrap Eclipse;AC=MS:1003029	NT=Lys-C;AC=MS:1001309	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	20 ppm	10 ppm	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=orbitrap;AC=MS:1000484	20	diaphragm	control immunoprecipitation
diaphragm lysate control immunoprecipitation	Mus musculus	diaphragm	not available	1	normal	tissue	immunoprecipitation	adult	C57BL/6	not available	control immunoprecipitation	20250914_E1_NE_FXYD6_IP_ctrl_Diaph_03	proteomic profiling by mass spectrometry	3	20250914_E1_NE_FXYD6_IP_ctrl_Diaph_03.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=vertebrates;VV=v1.1.0	NT=dia-acquisition;VV=v1.1.0	sdrf-annotate v0.1.0	Data-independent acquisition	NT=Orbitrap Eclipse;AC=MS:1003029	NT=Lys-C;AC=MS:1001309	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	20 ppm	10 ppm	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=orbitrap;AC=MS:1000484	20	diaphragm	control immunoprecipitation
```
