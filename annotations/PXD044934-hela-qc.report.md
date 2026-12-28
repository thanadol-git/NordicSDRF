# PXD044934-hela-qc — annotation report

Status: **REVIEW_PENDING_EXTERNAL**. The producer did not self-review or approve; an independent reviewer runs next.

- SDRF: `annotations/PXD044934-hela-qc.sdrf.tsv`, sha256 `7be1bbe6639aef9f9e2f03508d7da843aae61708fa8481919aa418162c8832a5`
- Evidence manifest: `annotations/PXD044934-hela-qc.evidence.json` (36 claims, schema-check valid, manifest-coverage complete)
- Validation log: `annotations/PXD044934-hela-qc.validation.txt`
- Built from `scratchpad/PXD044934/hela-qc/` (samples.tsv, technical.tsv) with `sdrf-tools build`; tables written by `scratchpad/PXD044934/write_tables_v2.py`

## Content

HeLa single-shot proteome (Lys-C + trypsin), Exploris 480 + FAIMS.

- Rows: 1; columns: 43
- Templates: ms-proteomics, human, cell-lines (ms-proteomics v2.0.0 as bundled in sdrf-pipelines, same as the other siblings of this batch)
- Factor: none (no compared variable within this sibling)

| source name | rows |
|---|---|
| HeLa proteome | 1 |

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

## Reserved words

- `not available`: characteristics[passage number], characteristics[sample storage temperature]
- `not applicable`: none

## Open items and limitations

- PXD044934 is a multi-study deposit (InstaNovo): nine sibling SDRFs split the 67 RAW files by experiment; the PRIDE record-level instrument and digest (Exploris 480 / Eclipse; Trypsin + Lys-C) describe only part of it, so sdrf-tools reconcile record-level contradictions on other siblings are expected and answered per sibling.
- parse_sdrf validate-sdrf ran structurally only: the installed sdrf-pipelines lacks the OLS extras; ontology terms were checked one by one with sdrf-tools ols against OLS4 instead.
- sdrf-tools check reports UNIMOD:765 Met-loss and UNIMOD:766 Met-loss+Acetyl as 'hallucinated'; both exist in OLS4 unimod (sdrf-tools ols 'Met-loss' --ontology unimod returns UNIMOD:765 Met-loss and UNIMOD:766 Met-loss+Acetyl), so this is a checker table gap, not a wrong term.
- The HeLa QC .pdResult (598 MB) was read only in its first 5.2 MB (HTTP range from the PRIDE FTP over http); its WorkflowXML is complete in that range.
- No factor value: a single QC proteome run.

## SDRF

```tsv
source name	characteristics[organism]	characteristics[organism part]	characteristics[cell type]	characteristics[biological replicate]	characteristics[disease]	characteristics[material type]	characteristics[ancestry category]	characteristics[age]	characteristics[sex]	characteristics[cell line]	characteristics[cellosaurus accession]	characteristics[cellosaurus name]	characteristics[sampling site]	characteristics[passage number]	characteristics[culture medium]	characteristics[sample storage temperature]	assay name	technology type	comment[data file]	comment[sdrf version]	comment[sdrf template]	comment[sdrf template]	comment[sdrf template]	comment[sdrf annotation tool]	comment[proteomics data acquisition method]	comment[instrument]	comment[cleavage agent details]	comment[cleavage agent details]	comment[label]	comment[fraction identifier]	comment[dissociation method]	comment[collision energy]	comment[precursor mass tolerance]	comment[fragment mass tolerance]	comment[reduction reagent]	comment[alkylation reagent]	comment[modification parameters]	comment[modification parameters]	comment[modification parameters]	comment[modification parameters]	comment[modification parameters]	comment[ms2 mass analyzer]
HeLa proteome	Homo sapiens	uterine cervix	epithelial cell	1	endocervical adenocarcinoma	cell line	African American	30Y6M	female	HeLa	CVCL_0030	HeLa	uterine cervix	not available	Dulbecco's Modified Eagle Medium	not available	20230606_MK_E1200_MVL_FAIMS_2CV_15cm_70min_0000_DDA_200ng_QC1_Hela_QC	proteomic profiling by mass spectrometry	20230606_MK_E1200_MVL_FAIMS_2CV_15cm_70min_0000_DDA_200ng_QC1_Hela_QC.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=human;VV=v1.1.0	NT=cell-lines;VV=v1.1.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Orbitrap Exploris 480;AC=MS:1003028	NT=Lys-C;AC=MS:1001309	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	28 NCE	10 ppm	0.02 Da	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Protein N-term;MT=Variable	NT=Met-loss;AC=UNIMOD:765;PP=Protein N-term;TA=M;MT=Variable	NT=Met-loss+Acetyl;AC=UNIMOD:766;PP=Protein N-term;TA=M;MT=Variable	NT=orbitrap;AC=MS:1000484
```
