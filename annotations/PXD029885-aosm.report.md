# PXD029885-aosm annotation report

Status: REPAIRED_AWAITING_REVIEW

## Size
- Rows: 1
- Columns: 32
- Digest: `d3ba77b7d5a1da1854273c777a965d090b94450e497f86a7ed44dc602c81a971`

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
Provenance `--step revise` appended.

## Repair round 3 after independent FAIL
Review `annotations/PXD029885-aosm.review.json` (sha256 `825a4ceaa7ef5b9840b3fadc94328e78065ec7c0a9a2a3e0cefaeb6434302e39`) failed digest `214811b0`; recorded as provenance entry 4.
- Important finding 4:0 fixed: added `characteristics[sample material]` = `tryptic digest of isolated asialo ovine submaxillary mucin, C18 HPLC fractions 23-25` (paper: isolated OSM, neuraminidase-converted AOSM, trypsin digest; RAW name: C18HPLC_fr23_24_25). No vendor or lot recorded.
- Minor finding 4:1 fixed: added `comment[collision energy]` = `27% NCE;32% NCE;39% NCE` from the RAW header (HCD, stepped).
- Minor findings left open: biological/technical replicate not documented; `neuraminidase` has no NCIT/EFO treatment term.
- Round 3 validation: validate-sdrf `-t ms-proteomics -t vertebrates` exit 0 with warnings; structure OK; check CLEAN; score 83/100; convert-openms exit 0; schema-check, manifest-coverage, manifest-scope exit 0; provenance check OK.
- Pre-repair copy: `scratchpad/PXD029885/before-repair-r3/PXD029885-aosm.sdrf.tsv`. Provenance `revise` entry 5 addresses 4:0 and 4:1.

## Review
Round 3 re-review pending. Earlier history: Independent re-review PASS. Report `/tmp/nordic-promote-triage/reviews/PXD029885-aosm.review.json` sha256 `1b49a49fcc1a110f4f784e0bfd833efae30b9c4dbcccf4555391f1fc971c9288`. Review-gate APPROVED for digest `214811b0ede469ff9adc05f09581c442e05edead7a4fc120d22247dba665b7f1`. Provenance `--require-review` OK.

Minor findings left open at that review: custom MappingL search mod undocumented; neuraminidase inferred from AOSM identity rather than a Methods step for this mucin.

Held with sibling files: the PXD029885 set is not contribute-ready while intact is blocked, bottom-up is under re-review, and six glycoprotease RAWs remain unannotated.

## Open items
- `not available`: disease; developmental stage; strain; sex; reduction; alkylation.
- Limitations are listed in PXD029885-aosm.evidence.json.
