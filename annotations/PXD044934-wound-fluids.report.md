# PXD044934-wound-fluids — annotation report

Status: **REVIEW_PENDING_EXTERNAL**. The producer did not self-review or approve; an independent reviewer runs next.

- SDRF: `annotations/PXD044934-wound-fluids.sdrf.tsv`, sha256 `3442c7fd68e6eaaae14608c6fbf56296f11b259ccd93c327343684fe76f3982b`
- Evidence manifest: `annotations/PXD044934-wound-fluids.evidence.json` (28 claims, schema-check valid, manifest-coverage complete)
- Validation log: `annotations/PXD044934-wound-fluids.validation.txt`
- Built from `scratchpad/PXD044934/wound-fluids/` (samples.tsv, technical.tsv) with `sdrf-tools build`; tables written by `scratchpad/PXD044934/write_tables_v2.py`

## Content

Two venous-leg-ulcer wound exudates from dressings (reanalysed PXD025748 RAW), Q Exactive.

- Rows: 2; columns: 33
- Templates: ms-proteomics, human (ms-proteomics v2.0.0 as bundled in sdrf-pipelines, same as the other siblings of this batch)
- Factor: none (no compared variable within this sibling)

| source name | rows |
|---|---|
| wound exudate HYC | 1 |
| wound exudate MEC | 1 |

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

- `not available`: characteristics[age], characteristics[ancestry category], characteristics[individual], characteristics[sex]
- `not applicable`: none

## Open items and limitations

- PXD044934 is a multi-study deposit (InstaNovo): nine sibling SDRFs split the 67 RAW files by experiment; the PRIDE record-level instrument and digest (Exploris 480 / Eclipse; Trypsin + Lys-C) describe only part of it, so sdrf-tools reconcile record-level contradictions on other siblings are expected and answered per sibling.
- parse_sdrf validate-sdrf ran structurally only: the installed sdrf-pipelines lacks the OLS extras; ontology terms were checked one by one with sdrf-tools ols against OLS4 instead.
- sdrf-tools check reports UNIMOD:765 Met-loss and UNIMOD:766 Met-loss+Acetyl as 'hallucinated'; both exist in OLS4 unimod (sdrf-tools ols 'Met-loss' --ontology unimod returns UNIMOD:765 Met-loss and UNIMOD:766 Met-loss+Acetyl), so this is a checker table gap, not a wrong term.
- Which patient, wound type and timepoint HYC and MEC correspond to is not stated in PanoramaWeb PXD025748, the original paper or the InstaNovo SI; individual, age, sex, ancestry and sampling time are left 'not available'.
- Wound_fluid_human.pdResult (1.8 GB) was read only in its first 16 MB; the WorkflowXML is complete in that range.

## SDRF

```tsv
source name	characteristics[organism]	characteristics[organism part]	characteristics[biological replicate]	characteristics[disease]	characteristics[ancestry category]	characteristics[age]	characteristics[sex]	characteristics[individual]	assay name	technology type	comment[data file]	comment[sdrf version]	comment[sdrf template]	comment[sdrf template]	comment[sdrf annotation tool]	comment[proteomics data acquisition method]	comment[instrument]	comment[cleavage agent details]	comment[label]	comment[fraction identifier]	comment[dissociation method]	comment[collision energy]	comment[precursor mass tolerance]	comment[fragment mass tolerance]	comment[reduction reagent]	comment[alkylation reagent]	comment[modification parameters]	comment[modification parameters]	comment[modification parameters]	comment[modification parameters]	comment[modification parameters]	comment[ms2 mass analyzer]
wound exudate HYC	Homo sapiens	wound fluid	1	varicose ulcer	not available	not available	not available	not available	20190905_KMJ_JUT_Louise_HYC	proteomic profiling by mass spectrometry	20190905_KMJ_JUT_Louise_HYC.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=human;VV=v1.1.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Q Exactive;AC=MS:1001911	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	25 NCE	10 ppm	0.02 Da	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Protein N-term;MT=Variable	NT=Met-loss;AC=UNIMOD:765;PP=Protein N-term;TA=M;MT=Variable	NT=Met-loss+Acetyl;AC=UNIMOD:766;PP=Protein N-term;TA=M;MT=Variable	NT=orbitrap;AC=MS:1000484
wound exudate MEC	Homo sapiens	wound fluid	1	varicose ulcer	not available	not available	not available	not available	20190905_KMJ_JUT_Louise_MEC	proteomic profiling by mass spectrometry	20190905_KMJ_JUT_Louise_MEC.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=human;VV=v1.1.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Q Exactive;AC=MS:1001911	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	25 NCE	10 ppm	0.02 Da	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Protein N-term;MT=Variable	NT=Met-loss;AC=UNIMOD:765;PP=Protein N-term;TA=M;MT=Variable	NT=Met-loss+Acetyl;AC=UNIMOD:766;PP=Protein N-term;TA=M;MT=Variable	NT=orbitrap;AC=MS:1000484
```
