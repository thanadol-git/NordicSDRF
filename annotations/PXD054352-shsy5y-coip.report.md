# PXD054352-shsy5y-coip — annotation report

Status: **REVIEW_PENDING_EXTERNAL**. The producer did not self-review or approve; an independent reviewer runs next.

- SDRF: `annotations/PXD054352-shsy5y-coip.sdrf.tsv`, sha256 `b1ee0816eeaa02a68c91b9f0ce685e99a6b5093323d6556ec12c6c42dfefe4dd`
- Evidence manifest: `annotations/PXD054352-shsy5y-coip.evidence.json` (37 claims, schema-check valid, manifest-coverage complete)
- Validation log: `annotations/PXD054352-shsy5y-coip.validation.txt`
- Provenance: `annotations/PXD054352-shsy5y-coip.provenance.json` (annotate entry)
- Built from `scratchpad/PXD054352/shsy5y-coip/` (samples.tsv, technical.tsv) with `sdrf-tools build`; tables written by `scratchpad/PXD054352/scripts/write_tables.py`

## Content

Anti-FLAG co-IP from SH-SY5Y cells transfected with FXYD6-FLAG or control vector, DDA on Orbitrap Eclipse (Fig. 5G, Fig. S5M).

- Rows: 6; columns: 43
- Templates: ms-proteomics, human, cell-lines (ms-proteomics v2.0.0, others at their spec `latest`)
- Factors: factor value[sample group]
- Sources: 6

| source name | rows |
|---|---|
| SH-SY5Y control vector anti-FLAG IP replicate 1 | 1 |
| SH-SY5Y control vector anti-FLAG IP replicate 2 | 1 |
| SH-SY5Y control vector anti-FLAG IP replicate 3 | 1 |
| SH-SY5Y FXYD6-FLAG construct anti-FLAG IP replicate 1 | 1 |
| SH-SY5Y FXYD6-FLAG construct anti-FLAG IP replicate 2 | 1 |
| SH-SY5Y FXYD6-FLAG construct anti-FLAG IP replicate 3 | 1 |

## Validation (exit codes)

| step | exit |
|---|---|
| parse_sdrf validate-sdrf | 0 |
| sdrf-tools structure | 0 |
| sdrf-tools check | 0 |
| sdrf-tools score | 0 |
| sdrf-tools rules | 0 |
| sdrf-tools reconcile | 1 |
| sdrf-tools schema-check (manifest) | 0 |
| sdrf-tools manifest-coverage | 0 |
| parse_sdrf convert-openms (scratch dir) | 0 |

Notes:
- `sdrf-tools reconcile` compares with the PRIDE project-level fields (organism mouse only, instrument timsTOF Pro 2), which describe only part of this multi-experiment deposit; each contradiction is answered by this sibling's own evidence (Cellosaurus organism, RAW header instrument) in the manifest.

## Reserved words

- `not available`: characteristics[age], characteristics[cell type], characteristics[developmental stage]
- `not applicable`: none

## Open items and limitations

- PXD054352 is a multi-experiment deposit (1216 runs: diaphragm cryosections, plate controls, single fibres, myoblast time course, tissue GPF, co-IPs, plus runs of other studies). It is split into eight sibling SDRFs; the PRIDE record-level fields (instrument timsTOF Pro 2, sample-processing text that starts with sciatic nerves) describe only part of it, so reconcile contradictions on other siblings are expected.
- Blocked runs are listed in annotations/PXD054352.BLOCKED.md (blanks, test injections, sciatic-nerve, aged/young NMJ slices, 'Profit_Diaphragm' DDA runs).
- The PhD thesis that the PRIDE protocol cites (L. Schmidt, Univ. Cologne, kups.ub.uni-koeln.de/74364) could not be retrieved (connection refused), and the journal reporting summary PDF is a scan without text; sex of the animals is therefore not available.
- parse_sdrf validate-sdrf was run with ontology checks where the local sdrf-pipelines allows; terms were checked individually with sdrf-tools verify/ols against OLS4.
- MaxQuant raw names (MSK208) differ from the deposited names; mapped by experiment name (Ctrl_DDA_01-03, FxIP_DDA_01-03).

## SDRF

```tsv
source name	characteristics[organism]	characteristics[organism part]	characteristics[cell type]	characteristics[biological replicate]	characteristics[disease]	characteristics[material type]	characteristics[enrichment process]	characteristics[age]	characteristics[sex]	characteristics[developmental stage]	characteristics[cell line]	characteristics[cellosaurus accession]	characteristics[cellosaurus name]	characteristics[sampling site]	characteristics[sample group]	assay name	technology type	comment[technical replicate]	comment[data file]	comment[sdrf version]	comment[sdrf template]	comment[sdrf template]	comment[sdrf template]	comment[sdrf annotation tool]	comment[proteomics data acquisition method]	comment[instrument]	comment[cleavage agent details]	comment[cleavage agent details]	comment[label]	comment[fraction identifier]	comment[dissociation method]	comment[collision energy]	comment[precursor mass tolerance]	comment[fragment mass tolerance]	comment[reduction reagent]	comment[alkylation reagent]	comment[modification parameters]	comment[modification parameters]	comment[modification parameters]	comment[modification parameters]	comment[ms2 mass analyzer]	factor value[sample group]
SH-SY5Y control vector anti-FLAG IP replicate 1	Homo sapiens	peripheral nervous system	not available	1	neuroblastoma	cell line	immunoprecipitation	not available	female	not available	SH-SY5Y	CVCL_0019	SH-SY5Y	bone marrow	control vector	20250911_E1_FXYD6_IP_SHS_Y5Y_Ctrl_DDA_01	proteomic profiling by mass spectrometry	1	20250911_E1_FXYD6_IP_SHS_Y5Y_Ctrl_DDA_01.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=human;VV=v1.1.0	NT=cell-lines;VV=v1.1.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Orbitrap Eclipse;AC=MS:1003029	NT=Lys-C;AC=MS:1001309	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	4.5 ppm	20 ppm	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Protein N-term;MT=Variable	NT=Phospho;AC=UNIMOD:21;TA=S,T,Y;MT=Variable	NT=orbitrap;AC=MS:1000484	control vector
SH-SY5Y control vector anti-FLAG IP replicate 2	Homo sapiens	peripheral nervous system	not available	2	neuroblastoma	cell line	immunoprecipitation	not available	female	not available	SH-SY5Y	CVCL_0019	SH-SY5Y	bone marrow	control vector	20250911_E1_FXYD6_IP_SHS_Y5Y_Ctrl_DDA_02	proteomic profiling by mass spectrometry	1	20250911_E1_FXYD6_IP_SHS_Y5Y_Ctrl_DDA_02.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=human;VV=v1.1.0	NT=cell-lines;VV=v1.1.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Orbitrap Eclipse;AC=MS:1003029	NT=Lys-C;AC=MS:1001309	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	4.5 ppm	20 ppm	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Protein N-term;MT=Variable	NT=Phospho;AC=UNIMOD:21;TA=S,T,Y;MT=Variable	NT=orbitrap;AC=MS:1000484	control vector
SH-SY5Y control vector anti-FLAG IP replicate 3	Homo sapiens	peripheral nervous system	not available	3	neuroblastoma	cell line	immunoprecipitation	not available	female	not available	SH-SY5Y	CVCL_0019	SH-SY5Y	bone marrow	control vector	20250911_E1_FXYD6_IP_SHS_Y5Y_Ctrl_DDA_03	proteomic profiling by mass spectrometry	1	20250911_E1_FXYD6_IP_SHS_Y5Y_Ctrl_DDA_03.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=human;VV=v1.1.0	NT=cell-lines;VV=v1.1.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Orbitrap Eclipse;AC=MS:1003029	NT=Lys-C;AC=MS:1001309	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	4.5 ppm	20 ppm	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Protein N-term;MT=Variable	NT=Phospho;AC=UNIMOD:21;TA=S,T,Y;MT=Variable	NT=orbitrap;AC=MS:1000484	control vector
SH-SY5Y FXYD6-FLAG construct anti-FLAG IP replicate 1	Homo sapiens	peripheral nervous system	not available	1	neuroblastoma	cell line	immunoprecipitation	not available	female	not available	SH-SY5Y	CVCL_0019	SH-SY5Y	bone marrow	FXYD6-FLAG construct	20250911_E1_FXYD6_IP_SHS_Y5Y_FxIP_DDA_01	proteomic profiling by mass spectrometry	1	20250911_E1_FXYD6_IP_SHS_Y5Y_FxIP_DDA_01.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=human;VV=v1.1.0	NT=cell-lines;VV=v1.1.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Orbitrap Eclipse;AC=MS:1003029	NT=Lys-C;AC=MS:1001309	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	4.5 ppm	20 ppm	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Protein N-term;MT=Variable	NT=Phospho;AC=UNIMOD:21;TA=S,T,Y;MT=Variable	NT=orbitrap;AC=MS:1000484	FXYD6-FLAG construct
SH-SY5Y FXYD6-FLAG construct anti-FLAG IP replicate 2	Homo sapiens	peripheral nervous system	not available	2	neuroblastoma	cell line	immunoprecipitation	not available	female	not available	SH-SY5Y	CVCL_0019	SH-SY5Y	bone marrow	FXYD6-FLAG construct	20250911_E1_FXYD6_IP_SHS_Y5Y_FxIP_DDA_02	proteomic profiling by mass spectrometry	1	20250911_E1_FXYD6_IP_SHS_Y5Y_FxIP_DDA_02.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=human;VV=v1.1.0	NT=cell-lines;VV=v1.1.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Orbitrap Eclipse;AC=MS:1003029	NT=Lys-C;AC=MS:1001309	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	4.5 ppm	20 ppm	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Protein N-term;MT=Variable	NT=Phospho;AC=UNIMOD:21;TA=S,T,Y;MT=Variable	NT=orbitrap;AC=MS:1000484	FXYD6-FLAG construct
SH-SY5Y FXYD6-FLAG construct anti-FLAG IP replicate 3	Homo sapiens	peripheral nervous system	not available	3	neuroblastoma	cell line	immunoprecipitation	not available	female	not available	SH-SY5Y	CVCL_0019	SH-SY5Y	bone marrow	FXYD6-FLAG construct	20250911_E1_FXYD6_IP_SHS_Y5Y_FxIP_DDA_03	proteomic profiling by mass spectrometry	1	20250911_E1_FXYD6_IP_SHS_Y5Y_FxIP_DDA_03.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=human;VV=v1.1.0	NT=cell-lines;VV=v1.1.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Orbitrap Eclipse;AC=MS:1003029	NT=Lys-C;AC=MS:1001309	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	4.5 ppm	20 ppm	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Protein N-term;MT=Variable	NT=Phospho;AC=UNIMOD:21;TA=S,T,Y;MT=Variable	NT=orbitrap;AC=MS:1000484	FXYD6-FLAG construct
```
