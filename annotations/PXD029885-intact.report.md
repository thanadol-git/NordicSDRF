# PXD029885-intact annotation report

Status: REVIEW_FAILED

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
Independent review of digest `a7fef155dff7d88519c3c448187c2558b3f31ff12ee170ce4d67aafbf6f2ff13` is FAIL. Important findings: all 21 intact RAW headers are Full MS only, which contradicts Data-dependent acquisition; DMEM is not established for secreted-reporter production; untreated MUC22 intact MS omits the annotated N-glycan. Provenance `--step review` recorded this FAIL. This file is not contribute-ready.

## Open items
- `not available`: age; dissociation method; precursor/fragment tolerance; ms2 resolution.
- Uncertain: SimpleCell Tn genotype on 190313/190406/190408/191108; MUC2_110/111 versus TR1/TR2; Lys-C versus trypsin tokens in some filenames and SI S2.
- Limitations are listed in PXD029885-intact.evidence.json.

