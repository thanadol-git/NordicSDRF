# PXD029877-plasma annotation report

**Review gate:** APPROVED (sha256 `b70f43af165cf2ad5e0508dad573848eef1495e5c0993d8a20291666b1b2169a`); reviewer: independent fresh-context subagent (`independent-hook-agent`), report `annotations/PXD029877-plasma.review.json`.

## Outputs

- `annotations/PXD029877-plasma.sdrf.tsv`: 127 rows x 44 columns; 127 raw files
- Evidence manifest: `annotations/PXD029877-plasma.evidence.json` (local evidence in `annotations/evidence/PXD029877/`)
- Validation log: `annotations/PXD029877-plasma.validation.txt`
- Templates: ms-proteomics 1.1.0, human 1.1.0, dia-acquisition 1.1.0, clinical-metadata 1.0.0, oncology-metadata 1.0.0

## Sample groups (factor values: rows)

- biliary tract disorder: 73
- gallbladder carcinoma: 54

## Key evidence

- **source name, assay name, comment[data file], characteristics[disease], factor value[disease] rows 1-127**: GBC_1-54 = gallbladder carcinoma (54); BBP_1-73 = benign biliary pathology, annotated as biliary tract disorder (MONDO:0004868) (73)
- **characteristics[tumor stage], characteristics[pre-existing condition] rows 1-127**: GBC rows: TNM as published (e.g. T4N2M1; 'Unknown' -> not available); gallstone history Yes -> cholelithiasis, No -> not applicable, Unknown -> not available. BBP rows: tumor stage not applicable, pre-existing condition not available
- **characteristics[developmental stage] rows 1-127**: adult (EFO:0001272)
- **characteristics[organism part], characteristics[material type], characteristics[cell type] rows 1-127**: blood plasma; organism part; not applicable
- **characteristics[ancestry category] rows 1-127**: African ancestry for GBC rows; not available for BBP rows
- **comment[cleavage agent details] rows 1-127**: Trypsin and Lys-C
- **comment[instrument], comment[dissociation method], comment[proteomics data acquisition method], comment[dia method], comment[scan window lower limit], comment[scan window upper limit], comment[isolation window width], comment[ms2 scan range] all rows, comment[ms1 scan range]**: TripleTOF 6600; beam-type CID; DIA (bare label for dia-acquisition); SWATH MS; 400; 900; not available (60 variable windows); 100-1800 m/z; MS1 400-900 m/z
- **comment[reduction reagent], comment[alkylation reagent] all rows**: DTT; iodoacetamide
- **comment[modification parameters] all rows**: Carbamidomethyl C fixed; Acetyl protein N-term, Oxidation M variable
- **characteristics[organism], characteristics[biological replicate], characteristics[age], characteristics[sex], characteristics[individual] all rows**: Homo sapiens; 1; age and sex not available; individual = run code
- **comment[sdrf version], comment[sdrf annotation tool], comment[sdrf template], technology type, comment[label], comment[fraction identifier], comment[technical replicate] all rows**: v1.1.0; manual curation; ms-proteomics, human, dia-acquisition v1.1.0, clinical-metadata v1.0.0, oncology-metadata v1.0.0; proteomic profiling by mass spectrometry; label free sample; 1; 1

## Validation

- `parse_sdrf validate-sdrf` (bare template names), `sdrf-tools structure`, `sdrf-tools reconcile` and `parse_sdrf convert-openms -t2`: see the final round in the validation log.
- `schema-check` and `manifest-coverage` pass for the evidence manifest.

## Values left as `not available`

- `characteristics[age]`
- `characteristics[ancestry category]`
- `characteristics[pre-existing condition]`
- `characteristics[sex]`
- `characteristics[tumor stage]`
- `comment[isolation window width]`

## Limitations / open items

- Isolation windows are variable-width (60 windows), so the width is 'not available'. No mass tolerances are given (Spectronaut dynamic), so those columns are omitted.
- The DDA library runs (high-pH fractionated pools) are not deposited; only the SWATH runs are annotated.
- BBP combines gallstone disease and cholecystitis, so the broader MONDO term 'biliary tract disorder' is used; per-patient diagnoses are not published.
- TNM strings (e.g. T4N2M1) are not NCIT terms, so parse_sdrf warns on characteristics[tumor stage]; they are kept verbatim from the supplementary table.

## Reviewer minor findings (non-blocking)

- characteristics[pre-existing condition], 26 GBC rows with Table S5 gallstone history 'No' (e.g. GBC_1, GBC_8, GBC_9, GBC_12): A recorded absence of gallstone history is encoded as 'not applicable', which reads as 'the attribute does not apply to this patient' rather than 'gallstones absent'; other comorbidities are simply unknown. Correction criterion: either keep it and state the Yes/No/Unknown mapping in the annotation n
- file-level: comment[precursor mass tolerance], comment[fragment mass tolerance]: Recommended ms-proteomics columns are absent. Acceptable because the paper gives no tolerances (Spectronaut default dynamic); convert-openms then assumes 10/20 ppm. Correction criterion: optional - add them with 'not available' only if downstream tooling tolerates it, otherwise leave as is with the 
- comment[instrument] all rows: TripleTOF 6600 contradicts the PRIDE project instrument field (TripleTOF 5600). The SDRF value is correct per the paper and the PRIDE protocol text; the raw-file header does not carry an explicit model string, so the manifest's '6600USER' (an Analyst user/account string) is weak corroboration. Corre

Not committed or contributed. Contribution (`sdrf-contribute`) is possible once approved.
