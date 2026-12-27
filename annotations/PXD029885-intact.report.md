# PXD029885-intact annotation report

Status: REVIEW_PENDING_EXTERNAL

## Size
- Rows: 21
- Columns: 41

## Templates
ms-proteomics v2.0.0, human v1.1.0, cell-lines v1.1.0, top-down v1.0.0. Middle-down intact O-glycodomain MS after Lys-C isolation.

## Sample groups
21 HEK293 reporter sources. Genotypes: SimpleCell Tn (4 reused 2019 Tn runs with unresolved COSMC/C1GALT1), HEK293KO C1GALT1, HEK293KO C1GALT1,GALNT7/10, HEK293KO COSMC KI B3GNT6. Treatments: none, PNGase F, neuraminidase.

## File mapping
21 of 34 deposited RAWs. All intact/glycodomain filenames that name a mucin reporter and a classical isolation digest.

## Validation
validate-sdrf exit 0 with warnings (technical replicate missing; PNGase F and neuraminidase not in NCIT/EFO). structure OK. rules exit 0. reconcile exit 0. convert-openms exit 1: precursor tolerance not available.

## Review
External reviewer hand-off. This producer did not dispatch, approve or self-review. Status REVIEW_PENDING_EXTERNAL.

## Open items
- `not available`: age; dissociation method; precursor/fragment tolerance; ms2 resolution.
- Uncertain: SimpleCell Tn genotype on 190313/190406/190408/191108; MUC2_110/111 versus TR1/TR2; Lys-C versus trypsin tokens in some filenames and SI S2.
- Limitations are listed in PXD029885-intact.evidence.json.

