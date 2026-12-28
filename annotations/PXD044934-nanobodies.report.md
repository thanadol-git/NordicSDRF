# PXD044934-nanobodies — annotation report

Status: **REVIEW_PENDING_EXTERNAL**. The producer did not self-review or approve; an independent reviewer runs next.

- SDRF: `annotations/PXD044934-nanobodies.sdrf.tsv`, sha256 `d0d1f528884764bdd0e1d61eee51360e4d5e0df71f0655834b59b6f89a2dbdd2`
- Evidence manifest: `annotations/PXD044934-nanobodies.evidence.json` (25 claims, schema-check valid, manifest-coverage complete)
- Validation log: `annotations/PXD044934-nanobodies.validation.txt`
- Built from `scratchpad/PXD044934/nanobodies/` (samples.tsv, technical.tsv) with `sdrf-tools build`; tables written by `scratchpad/PXD044934/write_tables_v2.py`

## Content

13 recombinant camelid nanobodies (E. coli-expressed), one trypsin digest and one DDA run each, Exploris 480 + FAIMS.

- Rows: 13; columns: 29
- Templates: ms-proteomics (ms-proteomics v2.0.0 as bundled in sdrf-pipelines, same as the other siblings of this batch)
- Factor: none (no compared variable within this sibling)

| source name | rows |
|---|---|
| nanobody AB1 | 1 |
| nanobody AB2 | 1 |
| nanobody AB3 | 1 |
| nanobody AB4 | 1 |
| nanobody AB5 | 1 |
| nanobody AB6 | 1 |
| nanobody AB7 | 1 |
| nanobody AB8 | 1 |
| nanobody AB9 | 1 |
| nanobody AB10 | 1 |
| nanobody AB11 | 1 |
| nanobody AB12 | 1 |
| nanobody AB13 | 1 |

## Validation (exit codes)

| step | exit |
|---|---|
| parse_sdrf validate-sdrf | 0 |
| sdrf-tools structure | 0 |
| sdrf-tools check | 1 |
| sdrf-tools score | 0 |
| sdrf-tools rules | 0 |
| sdrf-tools reconcile | 0 |
| sdrf-tools schema-check (manifest) | 0 |
| sdrf-tools manifest-coverage | 0 |
| parse_sdrf convert-openms (scratch dir) | 0 |

Notes:
- `sdrf-tools check` exit 1 comes only from UNIMOD:765 Met-loss / UNIMOD:766 Met-loss+Acetyl being absent from its local table; both resolve in OLS4 unimod (checker gap, not a wrong term).
- `sdrf-tools reconcile` compares with the PRIDE project-level fields, which describe only the in-house Exploris/Eclipse Trypsin+Lys-C experiments of this multi-study deposit. Each contradiction is answered by this sibling's own evidence (RAW header instrument, per-file search enzyme), cited in the manifest.

## Reserved words

- `not available`: none
- `not applicable`: characteristics[disease], characteristics[organism part]

## Open items and limitations

- PXD044934 is a multi-study deposit (InstaNovo): nine sibling SDRFs split the 67 RAW files by experiment; the PRIDE record-level instrument and digest (Exploris 480 / Eclipse; Trypsin + Lys-C) describe only part of it, so sdrf-tools reconcile record-level contradictions on other siblings are expected and answered per sibling.
- parse_sdrf validate-sdrf ran structurally only: the installed sdrf-pipelines lacks the OLS extras; ontology terms were checked one by one with sdrf-tools ols against OLS4 instead.
- sdrf-tools check reports UNIMOD:765 Met-loss and UNIMOD:766 Met-loss+Acetyl as 'hallucinated'; both exist in OLS4 unimod (sdrf-tools ols 'Met-loss' --ontology unimod returns UNIMOD:765 Met-loss and UNIMOD:766 Met-loss+Acetyl), so this is a checker table gap, not a wrong term.
- No factor value: the 13 nanobodies are distinct analytes for de novo sequencing, not groups of a comparison.
- TPL_AB.pdResult (2.1 GB) was read only in its first 16 MB; the WorkflowXML with all search parameters is within that range.

## SDRF

```tsv
source name	characteristics[organism]	characteristics[organism part]	characteristics[biological replicate]	characteristics[disease]	characteristics[material type]	assay name	technology type	comment[data file]	comment[sdrf version]	comment[sdrf template]	comment[sdrf annotation tool]	comment[proteomics data acquisition method]	comment[instrument]	comment[cleavage agent details]	comment[label]	comment[fraction identifier]	comment[dissociation method]	comment[collision energy]	comment[precursor mass tolerance]	comment[fragment mass tolerance]	comment[reduction reagent]	comment[alkylation reagent]	comment[modification parameters]	comment[modification parameters]	comment[modification parameters]	comment[modification parameters]	comment[modification parameters]	comment[ms2 mass analyzer]
nanobody AB1	Camelidae	not applicable	1	not applicable	synthetic	20221124_MK_EVO_KK_FAIMS_2CV_Whisper100_40SPD_1475_denovo_AB1	proteomic profiling by mass spectrometry	20221124_MK_EVO_KK_FAIMS_2CV_Whisper100_40SPD_1475_denovo_AB1.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Orbitrap Exploris 480;AC=MS:1003028	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	10 ppm	0.02 Da	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Protein N-term;MT=Variable	NT=Met-loss;AC=UNIMOD:765;PP=Protein N-term;TA=M;MT=Variable	NT=Met-loss+Acetyl;AC=UNIMOD:766;PP=Protein N-term;TA=M;MT=Variable	NT=orbitrap;AC=MS:1000484
nanobody AB2	Camelidae	not applicable	1	not applicable	synthetic	20221124_MK_EVO_KK_FAIMS_2CV_Whisper100_40SPD_1475_denovo_AB2	proteomic profiling by mass spectrometry	20221124_MK_EVO_KK_FAIMS_2CV_Whisper100_40SPD_1475_denovo_AB2.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Orbitrap Exploris 480;AC=MS:1003028	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	10 ppm	0.02 Da	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Protein N-term;MT=Variable	NT=Met-loss;AC=UNIMOD:765;PP=Protein N-term;TA=M;MT=Variable	NT=Met-loss+Acetyl;AC=UNIMOD:766;PP=Protein N-term;TA=M;MT=Variable	NT=orbitrap;AC=MS:1000484
nanobody AB3	Camelidae	not applicable	1	not applicable	synthetic	20221124_MK_EVO_KK_FAIMS_2CV_Whisper100_40SPD_1475_denovo_AB3	proteomic profiling by mass spectrometry	20221124_MK_EVO_KK_FAIMS_2CV_Whisper100_40SPD_1475_denovo_AB3.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Orbitrap Exploris 480;AC=MS:1003028	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	10 ppm	0.02 Da	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Protein N-term;MT=Variable	NT=Met-loss;AC=UNIMOD:765;PP=Protein N-term;TA=M;MT=Variable	NT=Met-loss+Acetyl;AC=UNIMOD:766;PP=Protein N-term;TA=M;MT=Variable	NT=orbitrap;AC=MS:1000484
nanobody AB4	Camelidae	not applicable	1	not applicable	synthetic	20221124_MK_EVO_KK_FAIMS_2CV_Whisper100_40SPD_1475_denovo_AB4	proteomic profiling by mass spectrometry	20221124_MK_EVO_KK_FAIMS_2CV_Whisper100_40SPD_1475_denovo_AB4.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Orbitrap Exploris 480;AC=MS:1003028	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	10 ppm	0.02 Da	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Protein N-term;MT=Variable	NT=Met-loss;AC=UNIMOD:765;PP=Protein N-term;TA=M;MT=Variable	NT=Met-loss+Acetyl;AC=UNIMOD:766;PP=Protein N-term;TA=M;MT=Variable	NT=orbitrap;AC=MS:1000484
nanobody AB5	Camelidae	not applicable	1	not applicable	synthetic	20221124_MK_EVO_KK_FAIMS_2CV_Whisper100_40SPD_1475_denovo_AB5	proteomic profiling by mass spectrometry	20221124_MK_EVO_KK_FAIMS_2CV_Whisper100_40SPD_1475_denovo_AB5.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Orbitrap Exploris 480;AC=MS:1003028	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	10 ppm	0.02 Da	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Protein N-term;MT=Variable	NT=Met-loss;AC=UNIMOD:765;PP=Protein N-term;TA=M;MT=Variable	NT=Met-loss+Acetyl;AC=UNIMOD:766;PP=Protein N-term;TA=M;MT=Variable	NT=orbitrap;AC=MS:1000484
nanobody AB6	Camelidae	not applicable	1	not applicable	synthetic	20221124_MK_EVO_KK_FAIMS_2CV_Whisper100_40SPD_1475_denovo_AB6	proteomic profiling by mass spectrometry	20221124_MK_EVO_KK_FAIMS_2CV_Whisper100_40SPD_1475_denovo_AB6.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Orbitrap Exploris 480;AC=MS:1003028	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	10 ppm	0.02 Da	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Protein N-term;MT=Variable	NT=Met-loss;AC=UNIMOD:765;PP=Protein N-term;TA=M;MT=Variable	NT=Met-loss+Acetyl;AC=UNIMOD:766;PP=Protein N-term;TA=M;MT=Variable	NT=orbitrap;AC=MS:1000484
nanobody AB7	Camelidae	not applicable	1	not applicable	synthetic	20221124_MK_EVO_KK_FAIMS_2CV_Whisper100_40SPD_1475_denovo_AB7	proteomic profiling by mass spectrometry	20221124_MK_EVO_KK_FAIMS_2CV_Whisper100_40SPD_1475_denovo_AB7.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Orbitrap Exploris 480;AC=MS:1003028	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	10 ppm	0.02 Da	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Protein N-term;MT=Variable	NT=Met-loss;AC=UNIMOD:765;PP=Protein N-term;TA=M;MT=Variable	NT=Met-loss+Acetyl;AC=UNIMOD:766;PP=Protein N-term;TA=M;MT=Variable	NT=orbitrap;AC=MS:1000484
nanobody AB8	Camelidae	not applicable	1	not applicable	synthetic	20221124_MK_EVO_KK_FAIMS_2CV_Whisper100_40SPD_1475_denovo_AB8	proteomic profiling by mass spectrometry	20221124_MK_EVO_KK_FAIMS_2CV_Whisper100_40SPD_1475_denovo_AB8.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Orbitrap Exploris 480;AC=MS:1003028	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	10 ppm	0.02 Da	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Protein N-term;MT=Variable	NT=Met-loss;AC=UNIMOD:765;PP=Protein N-term;TA=M;MT=Variable	NT=Met-loss+Acetyl;AC=UNIMOD:766;PP=Protein N-term;TA=M;MT=Variable	NT=orbitrap;AC=MS:1000484
nanobody AB9	Camelidae	not applicable	1	not applicable	synthetic	20221124_MK_EVO_KK_FAIMS_2CV_Whisper100_40SPD_1475_denovo_AB9	proteomic profiling by mass spectrometry	20221124_MK_EVO_KK_FAIMS_2CV_Whisper100_40SPD_1475_denovo_AB9.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Orbitrap Exploris 480;AC=MS:1003028	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	10 ppm	0.02 Da	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Protein N-term;MT=Variable	NT=Met-loss;AC=UNIMOD:765;PP=Protein N-term;TA=M;MT=Variable	NT=Met-loss+Acetyl;AC=UNIMOD:766;PP=Protein N-term;TA=M;MT=Variable	NT=orbitrap;AC=MS:1000484
nanobody AB10	Camelidae	not applicable	1	not applicable	synthetic	20221124_MK_EVO_KK_FAIMS_2CV_Whisper100_40SPD_1475_denovo_AB10	proteomic profiling by mass spectrometry	20221124_MK_EVO_KK_FAIMS_2CV_Whisper100_40SPD_1475_denovo_AB10.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Orbitrap Exploris 480;AC=MS:1003028	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	10 ppm	0.02 Da	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Protein N-term;MT=Variable	NT=Met-loss;AC=UNIMOD:765;PP=Protein N-term;TA=M;MT=Variable	NT=Met-loss+Acetyl;AC=UNIMOD:766;PP=Protein N-term;TA=M;MT=Variable	NT=orbitrap;AC=MS:1000484
nanobody AB11	Camelidae	not applicable	1	not applicable	synthetic	20221124_MK_EVO_KK_FAIMS_2CV_Whisper100_40SPD_1475_denovo_AB11	proteomic profiling by mass spectrometry	20221124_MK_EVO_KK_FAIMS_2CV_Whisper100_40SPD_1475_denovo_AB11.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Orbitrap Exploris 480;AC=MS:1003028	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	10 ppm	0.02 Da	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Protein N-term;MT=Variable	NT=Met-loss;AC=UNIMOD:765;PP=Protein N-term;TA=M;MT=Variable	NT=Met-loss+Acetyl;AC=UNIMOD:766;PP=Protein N-term;TA=M;MT=Variable	NT=orbitrap;AC=MS:1000484
nanobody AB12	Camelidae	not applicable	1	not applicable	synthetic	20221124_MK_EVO_KK_FAIMS_2CV_Whisper100_40SPD_1475_denovo_AB12	proteomic profiling by mass spectrometry	20221124_MK_EVO_KK_FAIMS_2CV_Whisper100_40SPD_1475_denovo_AB12.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Orbitrap Exploris 480;AC=MS:1003028	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	10 ppm	0.02 Da	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Protein N-term;MT=Variable	NT=Met-loss;AC=UNIMOD:765;PP=Protein N-term;TA=M;MT=Variable	NT=Met-loss+Acetyl;AC=UNIMOD:766;PP=Protein N-term;TA=M;MT=Variable	NT=orbitrap;AC=MS:1000484
nanobody AB13	Camelidae	not applicable	1	not applicable	synthetic	20221124_MK_EVO_KK_FAIMS_2CV_Whisper100_40SPD_1475_denovo_AB13	proteomic profiling by mass spectrometry	20221124_MK_EVO_KK_FAIMS_2CV_Whisper100_40SPD_1475_denovo_AB13.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Orbitrap Exploris 480;AC=MS:1003028	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	10 ppm	0.02 Da	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Protein N-term;MT=Variable	NT=Met-loss;AC=UNIMOD:765;PP=Protein N-term;TA=M;MT=Variable	NT=Met-loss+Acetyl;AC=UNIMOD:766;PP=Protein N-term;TA=M;MT=Variable	NT=orbitrap;AC=MS:1000484
```
