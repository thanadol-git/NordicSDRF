# PXD044934-immunopeptidomics — annotation report

Status: **REVIEW_PENDING_EXTERNAL**. The producer did not self-review or approve; an independent reviewer runs next.

- SDRF: `annotations/PXD044934-immunopeptidomics.sdrf.tsv`, sha256 `057f44936eebd9673dc9c19e4e0659236ac88c60c6eae52b32c164c10cace065`
- Evidence manifest: `annotations/PXD044934-immunopeptidomics.evidence.json` (42 claims, schema-check valid, manifest-coverage complete)
- Validation log: `annotations/PXD044934-immunopeptidomics.validation.txt`
- Built from `scratchpad/PXD044934/immunopeptidomics/` (samples.tsv, technical.tsv) with `sdrf-tools build`; tables written by `scratchpad/PXD044934/write_tables_v2.py`

## Content

UWB1.289 HLA-I immunopeptidome, IFN-gamma vs control cultures (reanalysed PXD006939 RAW), Q Exactive HF.

- Rows: 6; columns: 47
- Templates: ms-proteomics, human, cell-lines, immunopeptidomics (ms-proteomics v2.0.0 as bundled in sdrf-pipelines, same as the other siblings of this batch)
- Factor: factor value[treatment]

| source name | rows |
|---|---|
| UWB1.289 IFNg-treated culture 1 | 1 |
| UWB1.289 IFNg-treated culture 2 | 1 |
| UWB1.289 IFNg-treated culture 4 | 1 |
| UWB1.289 control culture 2 | 1 |
| UWB1.289 control culture 3 | 1 |
| UWB1.289 control culture 4 | 1 |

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
| parse_sdrf convert-openms (scratch dir) | 1 |

Notes:
- `sdrf-tools reconcile` compares with the PRIDE project-level fields, which describe only the in-house Exploris/Eclipse Trypsin+Lys-C experiments of this multi-study deposit. Each contradiction is answered by this sibling's own evidence (RAW header instrument, per-file search enzyme), cited in the manifest.
- `parse_sdrf convert-openms` stops on `precursor mass tolerance = not available`; no deposited search states a tolerance for this sibling, so no value is invented to make the conversion run.

## Reserved words

- `not available`: characteristics[cell type], characteristics[culture medium], characteristics[mhc typing method], characteristics[passage number], comment[fragment mass tolerance], comment[precursor mass tolerance]
- `not applicable`: comment[reduction reagent]

## Open items and limitations

- PXD044934 is a multi-study deposit (InstaNovo): nine sibling SDRFs split the 67 RAW files by experiment; the PRIDE record-level instrument and digest (Exploris 480 / Eclipse; Trypsin + Lys-C) describe only part of it, so sdrf-tools reconcile record-level contradictions on other siblings are expected and answered per sibling.
- parse_sdrf validate-sdrf ran structurally only: the installed sdrf-pipelines lacks the OLS extras; ontology terms were checked one by one with sdrf-tools ols against OLS4 instead.
- sdrf-tools check reports UNIMOD:765 Met-loss and UNIMOD:766 Met-loss+Acetyl as 'hallucinated'; both exist in OLS4 unimod (sdrf-tools ols 'Met-loss' --ontology unimod returns UNIMOD:765 Met-loss and UNIMOD:766 Met-loss+Acetyl), so this is a checker table gap, not a wrong term.
- Only the R2 injection of six of the eight HLA-I cultures (IFNg 1,2,4; ctrl 2,3,4) is deposited in PXD044934; no technical replicate column is written because each source has one file here.
- FragPipe workflow/params file not deposited; tolerances 'not available'.
- HLA typing taken from the allele list in the text, not from supplemental Table S1 (not retrieved).

## SDRF

```tsv
source name	characteristics[organism]	characteristics[organism part]	characteristics[cell type]	characteristics[biological replicate]	characteristics[disease]	characteristics[material type]	characteristics[treatment]	characteristics[ancestry category]	characteristics[age]	characteristics[sex]	characteristics[cell line]	characteristics[cellosaurus accession]	characteristics[cellosaurus name]	characteristics[passage number]	characteristics[culture medium]	characteristics[sample storage temperature]	characteristics[mhc protein complex]	characteristics[immunopeptidome enrichment method]	characteristics[mhc typing]	characteristics[mhc typing method]	characteristics[antibody enrichment]	assay name	technology type	comment[data file]	comment[sdrf version]	comment[sdrf template]	comment[sdrf template]	comment[sdrf template]	comment[sdrf template]	comment[sdrf annotation tool]	comment[proteomics data acquisition method]	comment[instrument]	comment[cleavage agent details]	comment[label]	comment[fraction identifier]	comment[dissociation method]	comment[collision energy]	comment[precursor mass tolerance]	comment[fragment mass tolerance]	comment[reduction reagent]	comment[alkylation reagent]	comment[modification parameters]	comment[modification parameters]	comment[modification parameters]	comment[ms2 mass analyzer]	factor value[treatment]
UWB1.289 IFNg-treated culture 1	Homo sapiens	ovary	not available	1	ovarian carcinoma	cell line	Interferon Gamma	European ancestry	56Y	female	UWB1.289	CVCL_B079	UWB1.289	not available	not available	-20 °C	MHC class I protein complex	immunoaffinity purification (iodoacetamide)	HLA-A*03:01;HLA-A*68:01;HLA-B*07:02;HLA-C*03:32;HLA-C*07:02	not available	W6/32	20170608_QEh1_LC1_ChCh_FAMA_SA_HLAIp_UWB1289_IFNg_1_R2	proteomic profiling by mass spectrometry	20170608_QEh1_LC1_ChCh_FAMA_SA_HLAIp_UWB1289_IFNg_1_R2.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=human;VV=v1.1.0	NT=cell-lines;VV=v1.1.0	NT=immunopeptidomics;VV=v1.0.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Q Exactive HF;AC=MS:1002523	NT=unspecific cleavage;AC=MS:1001956	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	27 NCE	not available	not available	not applicable	NT=Iodoacetamide (IAA);AC=PRIDE:0000599	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Any N-term;MT=Variable	NT=orbitrap;AC=MS:1000484	Interferon Gamma
UWB1.289 IFNg-treated culture 2	Homo sapiens	ovary	not available	2	ovarian carcinoma	cell line	Interferon Gamma	European ancestry	56Y	female	UWB1.289	CVCL_B079	UWB1.289	not available	not available	-20 °C	MHC class I protein complex	immunoaffinity purification (iodoacetamide)	HLA-A*03:01;HLA-A*68:01;HLA-B*07:02;HLA-C*03:32;HLA-C*07:02	not available	W6/32	20170608_QEh1_LC1_ChCh_FAMA_SA_HLAIp_UWB1289_IFNg_2_R2	proteomic profiling by mass spectrometry	20170608_QEh1_LC1_ChCh_FAMA_SA_HLAIp_UWB1289_IFNg_2_R2.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=human;VV=v1.1.0	NT=cell-lines;VV=v1.1.0	NT=immunopeptidomics;VV=v1.0.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Q Exactive HF;AC=MS:1002523	NT=unspecific cleavage;AC=MS:1001956	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	27 NCE	not available	not available	not applicable	NT=Iodoacetamide (IAA);AC=PRIDE:0000599	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Any N-term;MT=Variable	NT=orbitrap;AC=MS:1000484	Interferon Gamma
UWB1.289 IFNg-treated culture 4	Homo sapiens	ovary	not available	4	ovarian carcinoma	cell line	Interferon Gamma	European ancestry	56Y	female	UWB1.289	CVCL_B079	UWB1.289	not available	not available	-20 °C	MHC class I protein complex	immunoaffinity purification (iodoacetamide)	HLA-A*03:01;HLA-A*68:01;HLA-B*07:02;HLA-C*03:32;HLA-C*07:02	not available	W6/32	20170608_QEh1_LC1_ChCh_FAMA_SA_HLAIp_UWB1289_IFNg_4_R2	proteomic profiling by mass spectrometry	20170608_QEh1_LC1_ChCh_FAMA_SA_HLAIp_UWB1289_IFNg_4_R2.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=human;VV=v1.1.0	NT=cell-lines;VV=v1.1.0	NT=immunopeptidomics;VV=v1.0.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Q Exactive HF;AC=MS:1002523	NT=unspecific cleavage;AC=MS:1001956	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	27 NCE	not available	not available	not applicable	NT=Iodoacetamide (IAA);AC=PRIDE:0000599	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Any N-term;MT=Variable	NT=orbitrap;AC=MS:1000484	Interferon Gamma
UWB1.289 control culture 2	Homo sapiens	ovary	not available	2	ovarian carcinoma	cell line	control	European ancestry	56Y	female	UWB1.289	CVCL_B079	UWB1.289	not available	not available	-20 °C	MHC class I protein complex	immunoaffinity purification (iodoacetamide)	HLA-A*03:01;HLA-A*68:01;HLA-B*07:02;HLA-C*03:32;HLA-C*07:02	not available	W6/32	20170608_QEh1_LC1_ChCh_FAMA_SA_HLAIp_UWB1289_ctrl_2_R2	proteomic profiling by mass spectrometry	20170608_QEh1_LC1_ChCh_FAMA_SA_HLAIp_UWB1289_ctrl_2_R2.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=human;VV=v1.1.0	NT=cell-lines;VV=v1.1.0	NT=immunopeptidomics;VV=v1.0.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Q Exactive HF;AC=MS:1002523	NT=unspecific cleavage;AC=MS:1001956	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	27 NCE	not available	not available	not applicable	NT=Iodoacetamide (IAA);AC=PRIDE:0000599	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Any N-term;MT=Variable	NT=orbitrap;AC=MS:1000484	control
UWB1.289 control culture 3	Homo sapiens	ovary	not available	3	ovarian carcinoma	cell line	control	European ancestry	56Y	female	UWB1.289	CVCL_B079	UWB1.289	not available	not available	-20 °C	MHC class I protein complex	immunoaffinity purification (iodoacetamide)	HLA-A*03:01;HLA-A*68:01;HLA-B*07:02;HLA-C*03:32;HLA-C*07:02	not available	W6/32	20170608_QEh1_LC1_ChCh_FAMA_SA_HLAIp_UWB1289_ctrl_3_R2	proteomic profiling by mass spectrometry	20170608_QEh1_LC1_ChCh_FAMA_SA_HLAIp_UWB1289_ctrl_3_R2.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=human;VV=v1.1.0	NT=cell-lines;VV=v1.1.0	NT=immunopeptidomics;VV=v1.0.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Q Exactive HF;AC=MS:1002523	NT=unspecific cleavage;AC=MS:1001956	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	27 NCE	not available	not available	not applicable	NT=Iodoacetamide (IAA);AC=PRIDE:0000599	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Any N-term;MT=Variable	NT=orbitrap;AC=MS:1000484	control
UWB1.289 control culture 4	Homo sapiens	ovary	not available	4	ovarian carcinoma	cell line	control	European ancestry	56Y	female	UWB1.289	CVCL_B079	UWB1.289	not available	not available	-20 °C	MHC class I protein complex	immunoaffinity purification (iodoacetamide)	HLA-A*03:01;HLA-A*68:01;HLA-B*07:02;HLA-C*03:32;HLA-C*07:02	not available	W6/32	20170608_QEh1_LC1_ChCh_FAMA_SA_HLAIp_UWB1289_ctrl_4_R2	proteomic profiling by mass spectrometry	20170608_QEh1_LC1_ChCh_FAMA_SA_HLAIp_UWB1289_ctrl_4_R2.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=human;VV=v1.1.0	NT=cell-lines;VV=v1.1.0	NT=immunopeptidomics;VV=v1.0.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Q Exactive HF;AC=MS:1002523	NT=unspecific cleavage;AC=MS:1001956	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	27 NCE	not available	not available	not applicable	NT=Iodoacetamide (IAA);AC=PRIDE:0000599	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Any N-term;MT=Variable	NT=orbitrap;AC=MS:1000484	control
```
