# PXD029885-aosm annotation report

Status: REVIEW_FAILED

## Size
- Rows: 1
- Columns: 31

## Templates
ms-proteomics v2.0.0, vertebrates v1.1.0. Native ovine mucin is not a human cell line.

## Sample groups
One source: AOSM trypsin after neuraminidase.

## File mapping
1 of 34 deposited RAWs. AOSM StcE and BT4244 RAWs are blocked.

## Validation
validate-sdrf exit 0 with warnings. structure OK. rules exit 0. reconcile exit 1: trypsin versus PRIDE Lys-C protocol. convert-openms exit 0 with warnings.

## Review
Independent review of digest `2e02cb003f6bd20c4e6fa383fca3d4ffae3f6a8a39bfb8a2aa11e289ca3115ee` is FAIL. Important finding: the AOSM trypsin RAW was acquired and searched with both ETD and HCD, but `comment[dissociation method]` records only HCD. Provenance `--step review` recorded this FAIL. This file is not contribute-ready.

## Open items
- `not available`: developmental stage; strain; sex; reduction; alkylation.
- Limitations are listed in PXD029885-aosm.evidence.json.

