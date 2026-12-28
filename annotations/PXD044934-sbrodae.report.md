# PXD044934-sbrodae — annotation report

Status: **REVIEW_PENDING_EXTERNAL**. The producer did not self-review or approve; an independent reviewer runs next.

- SDRF: `annotations/PXD044934-sbrodae.sdrf.tsv`, sha256 `9d98631a63eb0bcdce14654fdf3c96bdcde8567c77b6857d2a86195c4b113fd8`
- Evidence manifest: `annotations/PXD044934-sbrodae.evidence.json` (28 claims, schema-check valid, manifest-coverage complete)
- Validation log: `annotations/PXD044934-sbrodae.validation.txt`
- Built from `scratchpad/PXD044934/sbrodae/` (samples.tsv, technical.tsv) with `sdrf-tools build`; tables written by `scratchpad/PXD044934/write_tables_v2.py`

## Content

Candidatus Scalindua brodae enrichment co-culture (metaproteome), Eclipse + FAIMS.

- Rows: 1; columns: 33
- Templates: ms-proteomics, metaproteomics (ms-proteomics v2.0.0 as bundled in sdrf-pipelines, same as the other siblings of this batch)
- Factor: none (no compared variable within this sibling)

| source name | rows |
|---|---|
| Candidatus Scalindua brodae enrichment co-culture | 1 |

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

- `not available`: characteristics[geographic location]
- `not applicable`: characteristics[disease], characteristics[organism part]

## Open items and limitations

- PXD044934 is a multi-study deposit (InstaNovo): nine sibling SDRFs split the 67 RAW files by experiment; the PRIDE record-level instrument and digest (Exploris 480 / Eclipse; Trypsin + Lys-C) describe only part of it, so sdrf-tools reconcile record-level contradictions on other siblings are expected and answered per sibling.
- parse_sdrf validate-sdrf ran structurally only: the installed sdrf-pipelines lacks the OLS extras; ontology terms were checked one by one with sdrf-tools ols against OLS4 instead.
- sdrf-tools check reports UNIMOD:765 Met-loss and UNIMOD:766 Met-loss+Acetyl as 'hallucinated'; both exist in OLS4 unimod (sdrf-tools ols 'Met-loss' --ontology unimod returns UNIMOD:765 Met-loss and UNIMOD:766 Met-loss+Acetyl), so this is a checker table gap, not a wrong term.
- 'digested as described above' does not say whether the HeLa-only extra Lys-C step applied; Trypsin is recorded because the deposited search is Trypsin (Full) and the base protocol is trypsin-only.
- Only the primary search (Sb_proteome.fasta) is described; the secondary multi-proteome search changes the database, not the SDRF columns.

## SDRF

```tsv
source name	characteristics[sample name]	characteristics[environmental medium]	characteristics[geographic location]	characteristics[biological replicate]	characteristics[disease]	characteristics[organism part]	characteristics[organism]	assay name	technology type	comment[technical replicate]	comment[data file]	comment[sdrf version]	comment[sdrf template]	comment[sdrf template]	comment[sdrf annotation tool]	comment[proteomics data acquisition method]	comment[instrument]	comment[cleavage agent details]	comment[label]	comment[fraction identifier]	comment[dissociation method]	comment[collision energy]	comment[precursor mass tolerance]	comment[fragment mass tolerance]	comment[reduction reagent]	comment[alkylation reagent]	comment[modification parameters]	comment[modification parameters]	comment[modification parameters]	comment[modification parameters]	comment[modification parameters]	comment[ms2 mass analyzer]
Candidatus Scalindua brodae enrichment co-culture	Sbrodae	bioreactor	not available	1	not applicable	not applicable	Candidatus Scalindua brodae	20230608_EV_EVO_KK_FAIMS_2CV_Endurance_30SPD_1475_Sbrodae	proteomic profiling by mass spectrometry	1	20230608_EV_EVO_KK_FAIMS_2CV_Endurance_30SPD_1475_Sbrodae.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	NT=metaproteomics;VV=v1.0.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Orbitrap Eclipse;AC=MS:1003029	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	30 NCE	10 ppm	0.6 Da	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Chloroacetamide (ClAA);AC=PRIDE:0000600	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Protein N-term;MT=Variable	NT=Met-loss;AC=UNIMOD:765;PP=Protein N-term;TA=M;MT=Variable	NT=Met-loss+Acetyl;AC=UNIMOD:766;PP=Protein N-term;TA=M;MT=Variable	NT=orbitrap;AC=MS:1000484
```
