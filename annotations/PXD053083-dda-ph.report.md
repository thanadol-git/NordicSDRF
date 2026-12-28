# PXD053083 DDA ph SDRF report

Status: `REVIEW_PENDING_EXTERNAL`

Producer model: Composer

Step 0.5: `datasets/PXD053083` and `sandbox/PXD053083` were absent on bigbio/sdrf-annotated-datasets. This is a new annotation.

## File

- SDRF: `annotations/PXD053083-dda-ph.sdrf.tsv`
- 16 data rows, 47 columns
- Templates: `ms-proteomics@2.0.0`, `human@1.1.0`, `cell-lines@1.1.0`
- `comment[sdrf version]`: `v2.0.0`
- Evidence: `annotations/PXD053083-dda-ph.evidence.json`
- Provenance: `annotations/PXD053083-dda-ph.provenance.json`
- Validation log: `annotations/PXD053083-dda-ph.validation.txt`

These 16 RAW files share the DDA method of the interactome split but carry filename token `ph` and are absent from the deposited MaxQuant summary, so they are a separate SDRF.

## Design

| group | files | n |
|---|---|---|
| WT, bait p21, sample group ph | `2022-12-21_PG_FC_ph_WT_{1-4}.raw` | 4 |
| KO, bait p21, sample group ph | `2022-12-21_PG_FC_ph_KO_{1-4}.raw` | 4 |
| WT, bait p27, sample group ph | `2022-12-21_PG_FC_ph_p27_WT_{1-4}.raw` | 4 |
| KO, bait p27, sample group ph | `2022-12-21_PG_FC_ph_p27_KO_{1-4}.raw` | 4 |

Factors: AMBRA1 genotype and bait protein. `characteristics[sample group]=ph` records the filename token. `ph` is not interpreted as phosphopeptide enrichment.

Files without `p27` in the name are assigned bait p21 by parallelism with the MaxQuant-mapped 2022-12-19 files. That assignment is listed under uncertainties.

## Sample and technical values

Same HeLa sample values as the interactome split, including African American ancestry from Cellosaurus.

RAW headers: Q Exactive HF, DDA method `IP75min_Top15_FrankfurtLike.meth`, 27 NCE. Cleavage Trypsin + Lys-C from the paper. Search modifications and both mass tolerances are `not available` because these files are not in the MaxQuant deposit and the paper reports Spectronaut default tolerances.

## Validation

Round 2:

- `parse_sdrf validate-sdrf`: exit 0, warning missing `comment[technical replicate]`
- `sdrf-tools structure`: exit 0
- `parse_sdrf convert-openms`: exit 1 on precursor `not available`
- `sdrf-tools rules` with PXD053083 record and file list: exit 0
- `sdrf-tools check`: CLEAN, exit 0
- `sdrf-tools reconcile`: exit 0, MINOR cleavage agent unsupported by the PRIDE record
- evidence manifest schema-check valid; manifest-coverage exit 0

## not available

passage number, cell line authentication, sample storage temperature, precursor mass tolerance, fragment mass tolerance, modification parameters, reduction reagent, alkylation reagent.

## Uncertainties and limitations

- Meaning of filename token `ph` is unknown.
- Bait p21 on `ph_WT` / `ph_KO` files is inferred from parallel naming.
- Independent review was handed off; this producer did not dispatch, approve, or self-review.
