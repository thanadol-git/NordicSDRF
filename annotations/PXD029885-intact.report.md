# PXD029885-intact annotation report

Status: BLOCKED

## Size
- Rows: 21
- Columns: 47
- Digest: `82022d12568511aa642a2a7e397ef935ba2a333e6b53ad0f8dc1b5031bbd4d81`

## Templates
ms-proteomics v2.0.0, human v1.1.0, cell-lines v1.1.0, top-down v1.0.0. Middle-down intact O-glycodomain MS after Lys-C isolation.

## Sample groups
21 HEK293 reporter sources. Genotypes: SimpleCell Tn (4 reused 2019 Tn runs with unresolved COSMC/C1GALT1), HEK293KO C1GALT1, HEK293KO C1GALT1,GALNT7/10, HEK293KO COSMC KI B3GNT6. Treatments: none, PNGase F, neuraminidase.

## File mapping
21 of 34 deposited RAWs. All intact/glycodomain filenames that name a mucin reporter and a classical isolation digest. The six blocked StcE/BT4244/HC12 RAWs remain omitted.

## Repair after independent FAIL
Pre-repair copy: `scratchpad/PXD029885/intact-before-repair1.sdrf.tsv` (digest `a7fef155dff7d88519c3c448187c2558b3f31ff12ee170ce4d67aafbf6f2ff13`).

- Acquisition: DDA removed. All 21 intact RAW headers are TopDown Full MS only with no MS2 activation. Recorded `Full MS only`. PRIDE:0000659 has no Full MS-only descendant; no term was invented.
- Culture medium: set to `not available`. DMEM is named for adherent HEK293 and F17 for suspension HEK293; production medium is unnamed.
- Untreated MUC22 row 2: added Hex, HexNAc, dHex and NeuAc on Asn for NeuAc1-Gal5-GlcNAc4-Fuc1, plus Tn HexNAc.
- Oxidation/deamidation added where Supporting File 1 annotates them. Residual Tn HexNAc and core1 Hex(1)HexNAc(1) added on desialylated core3 MUC1.
- Manifest conflicts recorded for ms1 15K vs paper 7500, PRIDE Fusion vs header Lumos, and reporter-specific COSMC/C1GALT1 labels.
- Sampling site remains kidney: Fetal kidney is not a UBERON/BTO label; Cellosaurus xref is kidney.
- Technical replicate omitted: per-run identity is not known; 1 was not used as a placeholder.

## Validation
validate-sdrf exit 1: `Full MS only` is not a PRIDE term. Remaining warnings: technical replicate missing; PNGase F and neuraminidase not in NCIT/EFO. structure OK. check CLEAN. rules exit 0. reconcile exit 0. convert-openms exit 1: precursor tolerance not available.

## Review
Previous independent FAIL remains in provenance entries[1]. Repair left `comment[proteomics data acquisition method]` as `Full MS only` from the RAW headers. `parse_sdrf` exits 1 because that string is not a PRIDE term. OLS children of PRIDE:0000659 are only DDA, DIA, PRM and SRM. `not available` is not allowed. Unattended campaign mode stops further repair: a valid required acquisition term does not exist, and restoring DDA would contradict the Full MS-only headers. This file is not contribute-ready.

## Open items
- `not available`: age; culture medium; dissociation method; precursor/fragment tolerance; ms2 resolution.
- Acquisition ontology gap: Full MS only.
- Uncertain: SimpleCell Tn genotype on 190313/190406/190408/191108; MUC2_110/111 versus TR1/TR2; Lys-C versus trypsin tokens in some filenames and SI S2.
- Limitations are listed in PXD029885-intact.evidence.json.
