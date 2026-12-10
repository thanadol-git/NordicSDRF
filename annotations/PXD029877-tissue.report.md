# PXD029877-tissue annotation report

**Review gate:** APPROVED (sha256 `2fb8507f55df340a10c37fe1b0ef0b0c0d52f6438b28fdb170b7b0e987505f54`); reviewer: independent fresh-context subagent (`independent-hook-agent`), report `annotations/PXD029877-tissue.review.json`.

## Outputs

- `annotations/PXD029877-tissue.sdrf.tsv`: 46 rows x 41 columns; 46 raw files
- Evidence manifest: `annotations/PXD029877-tissue.evidence.json` (local evidence in `annotations/evidence/PXD029877/`)
- Validation log: `annotations/PXD029877-tissue.validation.txt`
- Templates: ms-proteomics 1.1.0, human 1.1.0, dia-acquisition 1.1.0, clinical-metadata 1.0.0, oncology-metadata 1.0.0

## Sample groups (factor values: rows)

- normal: 5
- cholelithiasis: 14
- gallbladder carcinoma: 27

## Key evidence

- **source name, assay name, comment[data file], characteristics[disease], factor value[disease] rows 1-46**: Gallbladder_Tissue_T7-37 (27) = gallbladder carcinoma; _S1-7,9-15 (14) = cholelithiasis (gallstone disease); _N1-5 (5) = normal gallbladder
- **characteristics[organism part], characteristics[biopsy site], characteristics[disease staging], characteristics[material type], characteristics[cell type] rows 1-46**: GBC rows: liver, biopsy site liver, Stage IV (NCIT:C27971); GD and normal rows: gallbladder, not applicable, not applicable; tissue; cell type not available
- **characteristics[ancestry category] rows 1-46**: African ancestry for GBC and GD rows; not available for normal rows
- **comment[cleavage agent details] rows 1-46**: Trypsin
- **comment[instrument], comment[dissociation method], comment[proteomics data acquisition method], comment[dia method], comment[scan window lower limit], comment[scan window upper limit], comment[isolation window width], comment[ms2 scan range] all rows**: TripleTOF 6600; beam-type CID; DIA (bare label for dia-acquisition); SWATH MS; 400; 900; not available (60 variable windows); 100-1800 m/z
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
- `characteristics[cell type]`
- `characteristics[sex]`
- `comment[isolation window width]`

## Limitations / open items

- Isolation windows are variable-width (60 windows), so the width is 'not available'. No mass tolerances are given (Spectronaut dynamic), so those columns are omitted.
- The DDA library runs (high-pH fractionated pools) are not deposited; only the SWATH runs are annotated.
- Gallbladder_Tissue_S13 is deposited but absent from the published GD per-sample list (GD 1-7, 9-12, 14, 15). It is annotated as cholelithiasis by its S code; its exclusion reason is not stated.
- Tissue origin is confounded with disease: all tumour samples are liver-metastasis biopsies, while GD and normal samples are gallbladder tissue.

## Reviewer minor findings (non-blocking)

- row 17 (gallbladder_tissue_S13): characteristics[disease], factor value[disease]: 'cholelithiasis' for S13 is inferred only from the file-name prefix. S13 is deposited but absent from the published GD per-sample list (GD 1-7, 9-12, 14, 15), and the paper reports 13 GD tissues, not 14.
- GBC rows 20-46: optional oncology-metadata columns: Tumour material is a liver metastasis of GBC. Optional characteristics[metastasis site]=liver (UBERON:0002107) could state this explicitly, beyond biopsy site and organism part.
- file: comment[precursor mass tolerance], comment[fragment mass tolerance], characteristics[developmental stage]: Recommended columns are absent (sdrf-tools score completeness 87/100).

Not committed or contributed. Contribution (`sdrf-contribute`) is possible once approved.
