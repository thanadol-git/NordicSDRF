# PXD029885-aosm annotation report

Status: REVIEW_PENDING_EXTERNAL

## Size
- Rows: 1
- Columns: 30
- Digest: `214811b0ede469ff9adc05f09581c442e05edead7a4fc120d22247dba665b7f1`

## Templates
ms-proteomics v2.0.0, vertebrates v1.1.0. Native ovine mucin is not a human cell line.

## Sample groups
One source: AOSM trypsin after neuraminidase.

## File mapping
1 of 34 deposited RAWs. This sibling covers only the AOSM trypsin RAW. StcE and BT4244 RAWs remain unannotated.

## Validation
validate-sdrf `-t ms-proteomics -t vertebrates` exit 0 with warnings. structure exit 0. check exit 0 CLEAN. convert-openms exit 0. rules exit 0. reconcile exit 1: trypsin versus PRIDE Lys-C protocol. schema-check, manifest-coverage and manifest-scope exit 0.

## Repair after independent FAIL
Important finding 1:0 fixed: `comment[dissociation method]` now records ETD `MS:1000598` and HCD `MS:1000422`.
Minor findings: biological replicate omitted (fixed); disease set to `not available` (set-not-available); material type omitted (fixed); treatment `neuraminidase` kept and finding rejected because OLS has no NCIT/EFO treatment term; manifest scoped to this sibling (fixed).
Provenance `--step revise` appended. This file is not contribute-ready.

## Open items
- `not available`: disease; developmental stage; strain; sex; reduction; alkylation.
- Limitations are listed in PXD029885-aosm.evidence.json.
