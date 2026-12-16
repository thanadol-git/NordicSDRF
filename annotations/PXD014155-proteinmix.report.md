# PXD014155-proteinmix — SDRF annotation report

**Status:** Review gate PASSED (approved receipt bound to current sha256)

- SDRF: `annotations/PXD014155-proteinmix.sdrf.tsv` — 16 rows × 32 columns; sha256 `d3db2a06a4a471bcdf176d3356e946fa222ac719287febd9c298faa1e45542d5`
- Templates: ms-proteomics@1.1.0
- Sources: 16 source names; 16 data files
- Evidence manifest: `annotations/PXD014155-proteinmix.evidence.json` (7 claims); validation log: `annotations/PXD014155.validation.txt` (1 round(s))

## Sample groups (factor values → rows)

- pair 1: 2
- pair 2: 2
- pair 3: 2
- pair 4: 2
- pair 5: 2
- pair 6: 2
- pair 7: 2
- pair 8: 2

## Validation (last round)

- `parse_sdrf validate-sdrf` exit 0
- `sdrf-tools structure` exit 0
- `sdrf-tools reconcile` exit 0
- `parse_sdrf validate-sdrf` exit 0
- `sdrf-tools structure` exit 0
- `sdrf-tools reconcile` exit 0
- `parse_sdrf validate-sdrf` exit 0
- `sdrf-tools structure` exit 0
- `parse_sdrf validate-sdrf` exit 0
- `sdrf-tools structure` exit 0
- `parse_sdrf validate-sdrf` exit 0
- `sdrf-tools structure` exit 0

## Independent review
- Verdict: **PASS** (reviewer: fresh-context subagent, `sdrf-adversarial-review`), artifact sha256 `d3db2a06a4a471bcdf176d3356e946fa222ac719287febd9c298faa1e45542d5`
- Remaining findings:
  - [minor] source name, characteristics[sample group], factor value[sample group], characteristics[biological replicate] rows 1-16: The deposited summary.txt numbers experiments 1-16 with no grouping, and no experimentalDesign file is deposited for VaryingConditions. The gap pattern (76, 79, 82, ...) is consistent with pairs and is disclosed in the manifest. Confirm it from the VaryingConditions zips or with the submitter, then 
  - [minor] characteristics[sample material], comment[reduction reagent], comment[alkylation reagent] rows 1-16: The PMC6597055 Data Availability names other PXDs. PRIDE PXD014155 lists no reference, but its identified PTM 'iodoacetamide derivatized residue' corroborates IAA. The limitation is disclosed. Checking proteinGroups in the deposited zip for BSA/CA/MYG/ADH would confirm the composition.
  - [minor] characteristics[organism] rows 1-16: characteristics[organism] is single-cardinality, so both species cannot be listed. The spec allows 'not applicable' and the species are kept in sample material. Acceptable, but downstream tools keyed on organism lose the species.
  - [minor] evidence manifest source 'rawhdr': The source location refers to 'the earlier PXD014155 report'; no header excerpt is under annotations/evidence/PXD014155/. The instrument value is still independently supported by the QEHF file prefix and the paper.

## Values left as `not available`

- comment[precursor mass tolerance]

## Open items / limitations

- PRIDE lists no publication for PXD014155 and the related paper (PMC6597055) states its data are in PXD008193 and PXD013458; the link is inferred from the same lab (Hojrup, SDU), submitter initials SOH (Soren Heissel), identical design (HeLa 1/5/10/30/60 min, simple 4-protein mix) and the PRIDE description of stabilised (methylated) and benzamidine-purified trypsin. Paper-only values are marked as such in claims.
- Precursor mass tolerance is not in the deposited parameters.txt (MaxQuant mqpar.xml not deposited): 'not available'.
- The digestion condition of each protein-mix pair (trypsin preparation, 2% vs 4% w/w, 1 h vs overnight) is not deposited; the paper describes more conditions than the 8 deposited pairs, so pairs cannot be mapped to conditions. Pair grouping itself is inferred from consecutive file numbers.
