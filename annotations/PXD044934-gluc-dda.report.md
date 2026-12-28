# PXD044934-gluc-dda — annotation report

Status: **REVIEW_PENDING_EXTERNAL**. The producer did not self-review or approve; an independent reviewer runs next.

- SDRF: `annotations/PXD044934-gluc-dda.sdrf.tsv`, sha256 `577af243da11d6aa29acd29c7a82c8453c2cba74178c74ef1b9ee79b99839c35`
- Evidence manifest: `annotations/PXD044934-gluc-dda.evidence.json` (39 claims, schema-check valid, manifest-coverage complete)
- Validation log: `annotations/PXD044934-gluc-dda.validation.txt`
- Built from `scratchpad/PXD044934/gluc-dda/` (samples.tsv, technical.tsv) with `sdrf-tools build`; tables written by `scratchpad/PXD044934/write_tables_v2.py`

## Content

HeLa lysate GluC degradome: 3 GluC-treated vs 3 mock-incubated aliquots of one lysate, DDA, Eclipse.

- Rows: 6; columns: 44
- Templates: ms-proteomics, human, cell-lines (ms-proteomics v2.0.0 as bundled in sdrf-pipelines, same as the other siblings of this batch)
- Factor: factor value[treatment]

| source name | rows |
|---|---|
| HeLa lysate mock-incubated control | 3 |
| HeLa lysate GluC-treated | 3 |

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

- `not available`: characteristics[passage number], characteristics[sample storage temperature]
- `not applicable`: none

## Open items and limitations

- PXD044934 is a multi-study deposit (InstaNovo): nine sibling SDRFs split the 67 RAW files by experiment; the PRIDE record-level instrument and digest (Exploris 480 / Eclipse; Trypsin + Lys-C) describe only part of it, so sdrf-tools reconcile record-level contradictions on other siblings are expected and answered per sibling.
- parse_sdrf validate-sdrf ran structurally only: the installed sdrf-pipelines lacks the OLS extras; ontology terms were checked one by one with sdrf-tools ols against OLS4 instead.
- sdrf-tools check reports UNIMOD:765 Met-loss and UNIMOD:766 Met-loss+Acetyl as 'hallucinated'; both exist in OLS4 unimod (sdrf-tools ols 'Met-loss' --ontology unimod returns UNIMOD:765 Met-loss and UNIMOD:766 Met-loss+Acetyl), so this is a checker table gap, not a wrong term.
- The GluC .pdResult (2.5 GB) was read only in its first 4.9 MB; its WorkflowXML is complete in that range.
- Semi-specific trypsin search (Trypsin (Semi)) has no SDRF column; recorded in the cleavage claim.

## SDRF

```tsv
source name	characteristics[organism]	characteristics[organism part]	characteristics[cell type]	characteristics[biological replicate]	characteristics[disease]	characteristics[material type]	characteristics[treatment]	characteristics[ancestry category]	characteristics[age]	characteristics[sex]	characteristics[cell line]	characteristics[cellosaurus accession]	characteristics[cellosaurus name]	characteristics[sampling site]	characteristics[passage number]	characteristics[culture medium]	characteristics[sample storage temperature]	assay name	technology type	comment[technical replicate]	comment[data file]	comment[sdrf version]	comment[sdrf template]	comment[sdrf template]	comment[sdrf template]	comment[sdrf annotation tool]	comment[proteomics data acquisition method]	comment[instrument]	comment[cleavage agent details]	comment[label]	comment[fraction identifier]	comment[dissociation method]	comment[collision energy]	comment[precursor mass tolerance]	comment[fragment mass tolerance]	comment[reduction reagent]	comment[alkylation reagent]	comment[modification parameters]	comment[modification parameters]	comment[modification parameters]	comment[modification parameters]	comment[ms2 mass analyzer]	factor value[treatment]
HeLa lysate mock-incubated control	Homo sapiens	uterine cervix	epithelial cell	1	endocervical adenocarcinoma	cell line	control	African American	30Y6M	female	HeLa	CVCL_0030	HeLa	uterine cervix	not available	Dulbecco's Modified Eagle Medium	not available	20230802_EV_KK_Evo_Whisper100_20SPD_FAIMS_2CV_1475_Ctrl1	proteomic profiling by mass spectrometry	1	20230802_EV_KK_Evo_Whisper100_20SPD_FAIMS_2CV_1475_Ctrl1.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=human;VV=v1.1.0	NT=cell-lines;VV=v1.1.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Orbitrap Eclipse;AC=MS:1003029	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	10 ppm	0.02 Da	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Protein N-term;MT=Variable	NT=Met-loss+Acetyl;AC=UNIMOD:766;PP=Protein N-term;TA=M;MT=Variable	NT=orbitrap;AC=MS:1000484	control
HeLa lysate mock-incubated control	Homo sapiens	uterine cervix	epithelial cell	1	endocervical adenocarcinoma	cell line	control	African American	30Y6M	female	HeLa	CVCL_0030	HeLa	uterine cervix	not available	Dulbecco's Modified Eagle Medium	not available	20230802_EV_KK_Evo_Whisper100_20SPD_FAIMS_2CV_1475_Ctrl2	proteomic profiling by mass spectrometry	2	20230802_EV_KK_Evo_Whisper100_20SPD_FAIMS_2CV_1475_Ctrl2.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=human;VV=v1.1.0	NT=cell-lines;VV=v1.1.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Orbitrap Eclipse;AC=MS:1003029	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	10 ppm	0.02 Da	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Protein N-term;MT=Variable	NT=Met-loss+Acetyl;AC=UNIMOD:766;PP=Protein N-term;TA=M;MT=Variable	NT=orbitrap;AC=MS:1000484	control
HeLa lysate mock-incubated control	Homo sapiens	uterine cervix	epithelial cell	1	endocervical adenocarcinoma	cell line	control	African American	30Y6M	female	HeLa	CVCL_0030	HeLa	uterine cervix	not available	Dulbecco's Modified Eagle Medium	not available	20230802_EV_KK_Evo_Whisper100_20SPD_FAIMS_2CV_1475_Ctrl3	proteomic profiling by mass spectrometry	3	20230802_EV_KK_Evo_Whisper100_20SPD_FAIMS_2CV_1475_Ctrl3.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=human;VV=v1.1.0	NT=cell-lines;VV=v1.1.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Orbitrap Eclipse;AC=MS:1003029	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	10 ppm	0.02 Da	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Protein N-term;MT=Variable	NT=Met-loss+Acetyl;AC=UNIMOD:766;PP=Protein N-term;TA=M;MT=Variable	NT=orbitrap;AC=MS:1000484	control
HeLa lysate GluC-treated	Homo sapiens	uterine cervix	epithelial cell	1	endocervical adenocarcinoma	cell line	Glutamyl Endopeptidase Protein Cleavage Reagent	African American	30Y6M	female	HeLa	CVCL_0030	HeLa	uterine cervix	not available	Dulbecco's Modified Eagle Medium	not available	20230802_EV_KK_Evo_Whisper100_20SPD_FAIMS_2CV_1475_GluC1	proteomic profiling by mass spectrometry	1	20230802_EV_KK_Evo_Whisper100_20SPD_FAIMS_2CV_1475_GluC1.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=human;VV=v1.1.0	NT=cell-lines;VV=v1.1.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Orbitrap Eclipse;AC=MS:1003029	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	10 ppm	0.02 Da	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Protein N-term;MT=Variable	NT=Met-loss+Acetyl;AC=UNIMOD:766;PP=Protein N-term;TA=M;MT=Variable	NT=orbitrap;AC=MS:1000484	Glutamyl Endopeptidase Protein Cleavage Reagent
HeLa lysate GluC-treated	Homo sapiens	uterine cervix	epithelial cell	1	endocervical adenocarcinoma	cell line	Glutamyl Endopeptidase Protein Cleavage Reagent	African American	30Y6M	female	HeLa	CVCL_0030	HeLa	uterine cervix	not available	Dulbecco's Modified Eagle Medium	not available	20230802_EV_KK_Evo_Whisper100_20SPD_FAIMS_2CV_1475_GluC2	proteomic profiling by mass spectrometry	2	20230802_EV_KK_Evo_Whisper100_20SPD_FAIMS_2CV_1475_GluC2.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=human;VV=v1.1.0	NT=cell-lines;VV=v1.1.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Orbitrap Eclipse;AC=MS:1003029	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	10 ppm	0.02 Da	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Protein N-term;MT=Variable	NT=Met-loss+Acetyl;AC=UNIMOD:766;PP=Protein N-term;TA=M;MT=Variable	NT=orbitrap;AC=MS:1000484	Glutamyl Endopeptidase Protein Cleavage Reagent
HeLa lysate GluC-treated	Homo sapiens	uterine cervix	epithelial cell	1	endocervical adenocarcinoma	cell line	Glutamyl Endopeptidase Protein Cleavage Reagent	African American	30Y6M	female	HeLa	CVCL_0030	HeLa	uterine cervix	not available	Dulbecco's Modified Eagle Medium	not available	20230802_EV_KK_Evo_Whisper100_20SPD_FAIMS_2CV_1475_GluC3	proteomic profiling by mass spectrometry	3	20230802_EV_KK_Evo_Whisper100_20SPD_FAIMS_2CV_1475_GluC3.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=human;VV=v1.1.0	NT=cell-lines;VV=v1.1.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Orbitrap Eclipse;AC=MS:1003029	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	10 ppm	0.02 Da	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Protein N-term;MT=Variable	NT=Met-loss+Acetyl;AC=UNIMOD:766;PP=Protein N-term;TA=M;MT=Variable	NT=orbitrap;AC=MS:1000484	Glutamyl Endopeptidase Protein Cleavage Reagent
```
