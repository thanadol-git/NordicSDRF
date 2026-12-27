# PXD029885-bottomup annotation report

Status: REVIEW_FAILED

## Size
- Rows: 6
- Columns: 44

## Templates
ms-proteomics v2.0.0, human v1.1.0, cell-lines v1.1.0. Bottom-up glycopeptide LC-MS/MS.

## Sample groups
Six HEK293 sources: MUC21 Glu-C, PSGL-1 Glu-C, SDC3 trypsin+Glu-C, MUC1 core3 Asp-N, MUC1 T7/T10 Asp-N, MUC20 trypsin.

## File mapping
6 of 34 deposited RAWs. Glycoprotease and HC12 bottom-up RAWs are blocked.

## Validation
validate-sdrf exit 0 with warnings after modification padding. structure OK. rules exit 0. reconcile exit 1 on analysis enzymes versus PRIDE Lys-C-only protocol. convert-openms exit 1 because PSGL-1/SDC3 precursor tolerance is not available.

## Review
Independent review of digest `d3f248a84bbec018a185d2109e0578ec10aafcc848f4d1aa3c2c02843907bb85` is FAIL. Important findings: DMEM is not uniquely supported because Methods also name F17; material type `cell line` describes the producing cells rather than the purified secreted reporter. Provenance `--step review` recorded this FAIL. This file is not contribute-ready.

## Open items
- `not available`: age; reduction; alkylation; PSGL-1 and SDC3 search settings.
- Uncertain: HCD written while ETD was also acquired.
- Limitations are listed in PXD029885-bottomup.evidence.json.

