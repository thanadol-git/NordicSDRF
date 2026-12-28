# PXD053083 DDA interactome SDRF report

Status: `REVIEW_PENDING_EXTERNAL`

Producer model: Composer

Step 0.5: `datasets/PXD053083` and `sandbox/PXD053083` were absent on bigbio/sdrf-annotated-datasets (`/tmp/bigbio-audit-main` and GitHub API 404). This is a new annotation.

## File

- SDRF: `annotations/PXD053083-dda-interactome.sdrf.tsv`
- 16 data rows, 48 columns
- Templates: `ms-proteomics@2.0.0`, `human@1.1.0`, `cell-lines@1.1.0`
- `comment[sdrf version]`: `v2.0.0`
- Evidence: `annotations/PXD053083-dda-interactome.evidence.json`
- Provenance: `annotations/PXD053083-dda-interactome.provenance.json`
- Validation log: `annotations/PXD053083-dda-interactome.validation.txt`

Sibling splits: `PXD053083-dda-ph` (DDA files with filename token `ph`) and `PXD053083-dia-ip` (2023 DIA IP files). The 48 deposited RAW files are partitioned with no overlap.

## Templates

Human HeLa cell-line bottom-up MS. These 16 files are DDA (`IP75min_Top15_FrankfurtLike.meth`, DD-MS). DIA files are in the DIA split because `structure` forbids DDA and DIA in one SDRF.

## Design

HeLa wild type or AMBRA1 knockout, Flag-p21 or Flag-p27 immunoprecipitation, biological replicates 1-4.

| group | files | n |
|---|---|---|
| WT, bait p21 | `2022-12-19_PG_FC_WT_{1-4}.raw` | 4 |
| KO, bait p21 | `2022-12-19_PG_FC_KO_{1-4}.raw` | 4 |
| WT, bait p27 | `2022-12-19_PG_FC_p27_WT_{1-4}.raw` | 4 |
| KO, bait p27 | `2022-12-19_PG_FC_p27_KO_{1-4}.raw` | 4 |

Factors: `factor value[AMBRA1 genotype]` (`wild type genotype` / `AMBRA1 knockout`) and `factor value[bait protein]` (`p21` / `p27`).

MaxQuant `summary.txt` maps `FC_WT_*` / `FC_KO_*` to experiments `WT_*` / `KO_*` and `FC_p27_*` to `p27_*`. Excel sheets `p21_analysis_interactome_pub` and `p27_analysis_interactome_pub` match that two-bait design. Filenames `FC_WT` / `FC_KO` omit `p21`; that assignment is listed under uncertainties.

## Sample values

Homo sapiens HeLa (`CVCL_0030`) from ATCC, DMEM, uterine cervix, epithelial cell, endocervical adenocarcinoma, African American, 30Y, female, adult. Organism part is the HeLa tissue of origin, not `not available` and not PRIDE `Cell culture`.

## Technical values

- Instrument: Q Exactive HF, from all 16 RAW headers
- Acquisition: DDA, PRIDE:0000627, from RAW headers (paper Methods describe DIA only)
- Collision energy: 27 NCE from RAW headers
- Cleavage: Trypsin and Lys-C from paper Methods
- Modifications and 20 ppm fragment tolerance: deposited MaxQuant search of these 16 files
- Label: label free sample
- Precursor tolerance: `not available` (absent from `parameters.txt`; no `mqpar.xml`)

## Validation

Round 2 after ancestry correction:

- `parse_sdrf validate-sdrf`: exit 0, warning that `comment[technical replicate]` is missing
- `sdrf-tools structure`: exit 0
- `parse_sdrf convert-openms`: exit 1, cannot read precursor mass tolerance `not available`
- `sdrf-tools rules` with PXD053083 `pride.json` and file list: exit 0, no finding
- `sdrf-tools check`: CLEAN, exit 0
- `sdrf-tools reconcile`: exit 0, MINOR `cleavage_agent_unsupported` because PRIDE never names the digest enzymes; paper Methods and MaxQuant summary are cited
- `schema-check --schema evidence-manifest`: valid
- `manifest-coverage`: exit 0

`parse_sdrf` ontology extras were not installed; structural validation ran.

## not available

`characteristics[passage number]`, `characteristics[cell line authentication]`, `characteristics[sample storage temperature]`, `comment[precursor mass tolerance]`, `comment[reduction reagent]`, `comment[alkylation reagent]`.

## Uncertainties and limitations

- Bait p21 on `FC_WT` / `FC_KO` files is reconstructed from MaxQuant experiment names plus the Excel p21 sheet.
- Paper n=4 and filename indices 1-4; PRIDE data protocol says three independent samples.
- Paper Methods describe DIA and Spectronaut 18 for all raw files; these 16 files are DDA and have a MaxQuant deposit.
- PRIDE protocol DDA 120 min Top20 disagrees with RAW method 75 min Top15.
- Age written `30Y` because Cellosaurus `30Y6M` is not a permitted age pattern.
- Disease written MONDO `endocervical adenocarcinoma` because the Cellosaurus NCIt HPV-related label had no MONDO match.
- GEO GSE85217 is a medulloblastoma microarray series, not a proteomics sample map.
- Independent review was handed off; this producer did not dispatch, approve, or self-review.
