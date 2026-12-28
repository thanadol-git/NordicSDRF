# PXD044934-herceptin — annotation report

Status: **REVIEW_PENDING_EXTERNAL**. The producer did not self-review or approve; an independent reviewer runs next.

- SDRF: `annotations/PXD044934-herceptin.sdrf.tsv`, sha256 `53db51094ce172ff3c08b16ca1a7284ba9fc7fdbc9a25fab43efa885045ba21b`
- Evidence manifest: `annotations/PXD044934-herceptin.evidence.json` (25 claims, schema-check valid, manifest-coverage complete)
- Validation log: `annotations/PXD044934-herceptin.validation.txt`
- Built from `scratchpad/PXD044934/herceptin/` (samples.tsv, technical.tsv, runs.tsv) with `sdrf-tools build`; tables written by `scratchpad/PXD044934/write_tables_v2.py`

## Content

Herceptin (trastuzumab) digested with five proteases (Peng et al. 2021 RAW), Orbitrap Fusion stepped HCD/EThcD; elastase run blocked.

- Rows: 5; columns: 29
- Templates: ms-proteomics (ms-proteomics v2.0.0 as bundled in sdrf-pipelines, same as the other siblings of this batch)
- Factor: none (no compared variable within this sibling)

| source name | rows |
|---|---|
| herceptin trypsin digest | 1 |
| herceptin GluC digest | 1 |
| herceptin LysC digest | 1 |
| herceptin LysN digest | 1 |
| herceptin thermolysin digest | 1 |

## Validation (exit codes)

| step | exit |
|---|---|
| parse_sdrf validate-sdrf | 0 |
| sdrf-tools structure | 0 |
| sdrf-tools check | 1 |
| sdrf-tools score | 0 |
| sdrf-tools rules | 0 |
| sdrf-tools reconcile | 1 |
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
- Peng2021_Herceptin_elastase.raw is not in this SDRF: see annotations/PXD044934.BLOCKED.md (no PSI-MS term for the unspecified elastase).
- EThcD spectra are present in every RAW (dual fragmentation on each precursor) but comment[dissociation method] holds a single value; HCD is recorded.
- The deposited search uses Carbamidomethyl (C) while the protocol alkylated with iodoacetic acid; kept as deposited.
- Herceptin is not a human-donor sample, so the human template was not applied; organism Homo sapiens reflects the humanized antibody sequence.

## SDRF

```tsv
source name	characteristics[organism]	characteristics[organism part]	characteristics[biological replicate]	characteristics[disease]	characteristics[material type]	assay name	technology type	comment[data file]	comment[sdrf version]	comment[sdrf template]	comment[sdrf annotation tool]	comment[proteomics data acquisition method]	comment[instrument]	comment[cleavage agent details]	comment[label]	comment[fraction identifier]	comment[dissociation method]	comment[collision energy]	comment[precursor mass tolerance]	comment[fragment mass tolerance]	comment[reduction reagent]	comment[alkylation reagent]	comment[modification parameters]	comment[modification parameters]	comment[modification parameters]	comment[modification parameters]	comment[modification parameters]	comment[ms2 mass analyzer]
herceptin trypsin digest	Homo sapiens	not applicable	1	not applicable	synthetic	Peng2021_Herceptin_tryp	proteomic profiling by mass spectrometry	Peng2021_Herceptin_tryp.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Orbitrap Fusion;AC=MS:1002416	NT=Trypsin;AC=MS:1001251	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	25 NCE;35 NCE;50 NCE	10 ppm	0.02 Da	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Iodoacetic acid (IAC);AC=PRIDE:0000601	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Protein N-term;MT=Variable	NT=Met-loss;AC=UNIMOD:765;PP=Protein N-term;TA=M;MT=Variable	NT=Met-loss+Acetyl;AC=UNIMOD:766;PP=Protein N-term;TA=M;MT=Variable	NT=orbitrap;AC=MS:1000484
herceptin GluC digest	Homo sapiens	not applicable	1	not applicable	synthetic	Peng2021_Herceptin_gluC	proteomic profiling by mass spectrometry	Peng2021_Herceptin_gluC.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Orbitrap Fusion;AC=MS:1002416	NT=glutamyl endopeptidase;AC=MS:1001917	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	25 NCE;35 NCE;50 NCE	10 ppm	0.02 Da	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Iodoacetic acid (IAC);AC=PRIDE:0000601	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Protein N-term;MT=Variable	NT=Met-loss;AC=UNIMOD:765;PP=Protein N-term;TA=M;MT=Variable	NT=Met-loss+Acetyl;AC=UNIMOD:766;PP=Protein N-term;TA=M;MT=Variable	NT=orbitrap;AC=MS:1000484
herceptin LysC digest	Homo sapiens	not applicable	1	not applicable	synthetic	Peng2021_Herceptin_lysC	proteomic profiling by mass spectrometry	Peng2021_Herceptin_lysC.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Orbitrap Fusion;AC=MS:1002416	NT=Lys-C;AC=MS:1001309	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	25 NCE;35 NCE;50 NCE	10 ppm	0.02 Da	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Iodoacetic acid (IAC);AC=PRIDE:0000601	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Protein N-term;MT=Variable	NT=Met-loss;AC=UNIMOD:765;PP=Protein N-term;TA=M;MT=Variable	NT=Met-loss+Acetyl;AC=UNIMOD:766;PP=Protein N-term;TA=M;MT=Variable	NT=orbitrap;AC=MS:1000484
herceptin LysN digest	Homo sapiens	not applicable	1	not applicable	synthetic	Peng2021_Herceptin_lysN	proteomic profiling by mass spectrometry	Peng2021_Herceptin_lysN.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Orbitrap Fusion;AC=MS:1002416	NT=Lys-N;AC=MS:1003093	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	25 NCE;35 NCE;50 NCE	10 ppm	0.02 Da	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Iodoacetic acid (IAC);AC=PRIDE:0000601	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Protein N-term;MT=Variable	NT=Met-loss;AC=UNIMOD:765;PP=Protein N-term;TA=M;MT=Variable	NT=Met-loss+Acetyl;AC=UNIMOD:766;PP=Protein N-term;TA=M;MT=Variable	NT=orbitrap;AC=MS:1000484
herceptin thermolysin digest	Homo sapiens	not applicable	1	not applicable	synthetic	Peng2021_Herceptin_thermolysin	proteomic profiling by mass spectrometry	Peng2021_Herceptin_thermolysin.raw	v2.0.0	NT=ms-proteomics;VV=v2.0.0	sdrf-annotate v0.1.0	NT=Data-dependent acquisition;AC=PRIDE:0000627	NT=Orbitrap Fusion;AC=MS:1002416	NT=Thermolysin;AC=MS:1003979	label free sample	1	NT=beam-type collision-induced dissociation;AC=MS:1000422	25 NCE;35 NCE;50 NCE	10 ppm	0.02 Da	NT=Tris(2-carboxyethyl)phosphine (TCEP);AC=PRIDE:0000609	NT=Iodoacetic acid (IAC);AC=PRIDE:0000601	NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed	NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable	NT=Acetyl;AC=UNIMOD:1;PP=Protein N-term;MT=Variable	NT=Met-loss;AC=UNIMOD:765;PP=Protein N-term;TA=M;MT=Variable	NT=Met-loss+Acetyl;AC=UNIMOD:766;PP=Protein N-term;TA=M;MT=Variable	NT=orbitrap;AC=MS:1000484
```
