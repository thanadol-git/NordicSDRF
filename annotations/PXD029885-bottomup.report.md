# PXD029885-bottomup annotation report

Status: REPAIRED_AWAITING_REVIEW

## Size
- Rows: 6
- Columns: 47
- Digest: `0307aeb047c8e4832bc29410f4079678760f8c6f44a8ba3a574ebb45a43759f6`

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

## Repair round 3 after independent FAIL
Review `annotations/PXD029885-bottomup.review.json` (sha256 `c23d145014852665452f72a0b06116597ef646b9edcab1ad95c266aab7be60f3`) failed digest `82f2c428`; recorded as provenance entry 4.
- Important finding 4:0 fixed: added a second `comment[dissociation method]` column `NT=electron transfer dissociation;AC=MS:1000598` on rows 1-6, beside HCD `MS:1000422`. RAW headers of all six runs record ActivationType ETD and HCD; paper Methods name HCD-MS2 and ETD-MS2; pdResults hold equal ETD/HCD spectra. The single-valued-column limitation, uncertainty and unresolved conflict were removed from the evidence manifest.
- Minor findings left open: `neuraminidase` has no NCIT/EFO treatment term; `comment[technical replicate]` not documented.
- Pre-repair copy: `scratchpad/PXD029885/before-repair-r3/PXD029885-bottomup.sdrf.tsv`. Provenance `revise` entry 5 addresses 4:0.

## Validation
Round 3: validate-sdrf `-t ms-proteomics -t human -t cell-lines` exit 0 with warnings (technical replicate recommended). structure OK. check CLEAN. score 95/100. schema-check, manifest-coverage, manifest-scope exit 0. convert-openms exit 1 unchanged (PSGL-1/SDC3 tolerance not available). provenance check OK.
Earlier rounds: validate-sdrf exit 0 with warnings. structure OK. check CLEAN. rules exit 0. reconcile exit 1 on analysis enzymes versus PRIDE Lys-C-only protocol. convert-openms exit 1 because PSGL-1/SDC3 precursor tolerance is not available.

## Review
Round 3 re-review pending. Earlier history: independent re-review PASS. Report `/tmp/nordic-promote-triage/reviews/PXD029885-bottomup.review.json` sha256 `a559fe8165d6ebca6acf7b82867d0382109c02526605356ba3d4c68c4825c5db`. Review-gate APPROVED for digest `82f2c428f6185c011aeb7854f0d50f1f896be8c0079376286c4baaa56c07c6df`. Provenance `--require-review` OK.

Minor findings left open: custom MappingL search mod omitted on searched rows; `kidney` coarser than Cellosaurus Fetal kidney.

Held with sibling files: the PXD029885 set is not contribute-ready while intact is blocked and six glycoprotease RAWs remain unannotated.

## Open items
- `not available`: age; culture medium; reduction; alkylation; PSGL-1 and SDC3 search settings.
- Uncertain: culture medium DMEM versus F17 unresolved.
- Limitations are listed in PXD029885-bottomup.evidence.json.
