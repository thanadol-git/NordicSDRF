# PXD029885-bottomup annotation report

Status: REVIEW_PENDING_EXTERNAL

## Size
- Rows: 6
- Columns: 46
- Digest: `82f2c428f6185c011aeb7854f0d50f1f896be8c0079376286c4baaa56c07c6df`

## Templates
ms-proteomics v2.0.0, human v1.1.0, cell-lines v1.1.0. Bottom-up glycopeptide LC-MS/MS of isolated O-glycodomain digests from purified secreted HEK293 mucin TR reporters.

## Sample groups
Six sources: MUC21 Glu-C, PSGL-1 Glu-C, SDC3 trypsin+Glu-C, MUC1 core3 Asp-N, MUC1 T7/T10 Asp-N, MUC20 trypsin.

## File mapping
6 of 34 deposited RAWs. Glycoprotease and HC12 bottom-up RAWs remain blocked and were not added.

## Repair after independent FAIL
Important findings:
- `characteristics[culture medium]`: DMEM was not uniquely supported. This paper names DMEM and F17 and does not assign either medium to reporter production. Production seeding at 0.25e6 cells/ml is not shown to be the F17 suspension protocol. Medium set to `not available`; DMEM/F17 recorded as an unresolved conflict.
- `characteristics[material type]`: `cell line` described the producing HEK293 cells. Assayed specimen is the isolated O-glycodomain digest of purified secreted recombinant reporters. Material type set to `synthetic` (SAMPLE-GUIDELINES: recombinant proteins). `characteristics[sample material]` added.

Minor findings:
- `characteristics[sampling site]`: rejected. Cellosaurus Fetal kidney did not resolve in UBERON/BTO; Cellosaurus xref is kidney.
- `characteristics[developmental stage]`: deferred. Cellosaurus age is Fetus; no EFO fetal-stage term.
- `comment[collision energy]`: fixed from identity-checked RAW headers.

## Validation
validate-sdrf exit 0 with warnings. structure OK. check CLEAN. rules exit 0. reconcile exit 1 on analysis enzymes versus PRIDE Lys-C-only protocol. convert-openms exit 1 because PSGL-1/SDC3 precursor tolerance is not available.

## Review
External reviewer hand-off. This producer does not self-review or approve. Previous independent FAIL remains on provenance entries[1]; this repair is `--step revise`.

## Open items
- `not available`: age; culture medium; reduction; alkylation; PSGL-1 and SDC3 search settings.
- Uncertain: HCD written while ETD was also acquired; culture medium DMEM versus F17 unresolved.
- Limitations are listed in PXD029885-bottomup.evidence.json.
