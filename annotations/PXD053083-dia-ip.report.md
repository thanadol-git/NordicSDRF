# PXD053083 DIA IP SDRF report

Status: `REVIEW_PENDING_EXTERNAL`

Producer model: Composer

Step 0.5: `datasets/PXD053083` and `sandbox/PXD053083` were absent on bigbio/sdrf-annotated-datasets. This is a new annotation.

## File

- SDRF: `annotations/PXD053083-dia-ip.sdrf.tsv`
- 16 data rows, 49 columns
- Templates: `ms-proteomics@2.0.0`, `human@1.1.0`, `cell-lines@1.1.0`, `dia-acquisition@1.1.0`
- `comment[sdrf version]`: `v2.0.0`
- Evidence: `annotations/PXD053083-dia-ip.evidence.json`
- Provenance: `annotations/PXD053083-dia-ip.provenance.json`
- Validation log: `annotations/PXD053083-dia-ip.validation.txt`

## Design

| group | files | n |
|---|---|---|
| WT, bait p27 | `2023-06-05_MS_PG_GM_IP_WT_{01-04}.raw` | 4 |
| KO, bait p27 | `2023-06-05_MS_PG_GM_IP_KO_{01-04}.raw` | 4 |
| WT, bait p21 | `2023-06-05_MS_PG_GM_IP_WT_P21_{01-04}.raw` | 4 |
| KO, bait p21 | `2023-06-05_MS_PG_GM_IP_KO_P21_{01-04}.raw` | 4 |

Factors: AMBRA1 genotype and bait protein. Files with `P21` are explicit. Files without a bait token are assigned p27 because the paper used Flag-p21 and Flag-p27 and the deposit has exactly two IP series of WT/KO n=4. That assignment is listed under uncertainties.

## Sample and technical values

Same HeLa sample values as the other splits.

RAW headers: Q Exactive HF, method `DIA60min_60kMS_32SsegNatalieLike2.meth`, stepped NCE 25, 27.5, 30. Paper Methods agree on DIA, 32 windows, and those NCE values. `comment[proteomics data acquisition method]` is the bare label `Data-independent acquisition` required by `dia-acquisition@1.1.0`; PRIDE:0000450.

Cleavage Trypsin + Lys-C from paper Methods. Modifications from paper Spectronaut settings and PRIDE data protocol. Search tolerances `not available` because the paper and PRIDE say default settings and the Spectronaut `.sne` archive was not downloaded whole.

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

passage number, cell line authentication, sample storage temperature, precursor mass tolerance, fragment mass tolerance, reduction reagent, alkylation reagent.

## Uncertainties and limitations

- Bait p27 on DIA files without `P21` is inferred.
- Paper gradient duration disagrees with the 60 min RAW method name; acquisition method was taken from the RAW header.
- Independent review was handed off; this producer did not dispatch, approve, or self-review.
