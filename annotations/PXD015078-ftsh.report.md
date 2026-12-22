# PXD015078-ftsh — SDRF annotation report

**Status:** Review gate PASSED (approved receipt bound to current sha256)

- SDRF: `annotations/PXD015078-ftsh.sdrf.tsv` — 24 rows × 37 columns; sha256 `7a1471a3c99b8fd13884eece8eb7bbc5c731cbb71fc2125518e94f30a658e60b`
- Templates: ms-proteomics + plants v1.1.0 + clinical-metadata v1.0.0
- Sources: 4 source names; 24 data files
- Evidence manifest: `annotations/PXD015078-ftsh.evidence.json` (16 claims); validation log: `annotations/PXD015078-ftsh.validation.txt` (1 round(s))

## Sample groups (factor values → rows)

- gun1-102 knockout | lincomycin: 6
- gun1-102 knockout | untreated: 6
- wild type | lincomycin: 6
- wild type | untreated: 6

## Validation (last round)

- `parse_sdrf validate-sdrf` exit 0
- `sdrf-tools structure` exit 0
- `sdrf-tools check` exit 0
- `sdrf-tools reconcile` exit 0
- `sdrf-tools schema-check` exit 0
- `sdrf-tools manifest-coverage` exit 0

## Independent review
- Verdict: **PASS** (reviewer: fresh-context subagent, `sdrf-adversarial-review`), artifact sha256 `7a1471a3c99b8fd13884eece8eb7bbc5c731cbb71fc2125518e94f30a658e60b`
- Remaining findings:
  - [minor] characteristics[organism part] all rows: pride.json sampleProcessingProtocol vs organismParts BTO:0000300 Cotyledon and description 'cotyledons extracts'. Acceptable as deposited; consider 'whole plant'/'seedling' only if the paper full text contradicts cotyledon dissection.
  - [minor] comment[technical replicate] 2 and 3 (all *_FtsH2_inclusion / *_FtsH5_inclusion rows): RAW header method '161215_3steps_35min_FTSH2_inclus_DoNotPick.meth' vs '161215_3steps_35min.meth'; note the 'DoNotPick' name conflicts with the protocol's 'if idle pick others'. Optionally record the inclusion list in a comment column.
  - [minor] comment[sdrf template] NT=clinical-metadata;VV=v1.0.0: TERMS.tsv: genotype usage = single-cell, invertebrates, clinical-metadata; plants template has no genotype column.
  - [minor] characteristics[treatment], factor value[treatment] rows with 'untreated': parse_sdrf warning; clinical-metadata guidance recommends 'untreated' for controls; dose absent from deposit.

## Values left as `not available`

- none

## Open items / limitations

- PXD015078 is split into two SDRFs by sample prep, instrument and search modifications: -supernatant (12 RAW, Q Exactive HF) and -ftsh (24 RAW, Q Exactive); together they claim all 36 RAW files once. The supernatant (soluble extract) and FtsH (Laemmli total extract) samples are separate extractions (RAW dates 2017-12 vs 2016-12), so sources are not shared.
- Full text of the paper is not open in Europe PMC; values come from the PRIDE protocols, deposited .msf files and RAW headers.
- Lincomycin concentration and exact light regime are not recorded in the deposit, so they are not encoded.
- Organism part 'cotyledon' follows PRIDE organismParts, the description and the 'Cot_' RAW names; the protocol says material was ground 6-DAS seedlings, which at this stage are dominated by cotyledons.
- The deposited *_semi files (semi-tryptic re-searches of the same RAW files) add no rows.
- Known tool behaviour: parse_sdrf warns that 'untreated' is not an NCIT/EFO term; it is the value the clinical-metadata template recommends for controls.
- Fraction identifier 1/2 for the hwFtsH/mFtsH bands is a curator ordering (high- before low-molecular-weight band); the band name is also in assay name and data file. Bands are only two targeted gel regions, not a full-lane fractionation.
- Each group has one total-protein extract (biological replicate 1); no FtsH replicate numbering exists in the deposit. Whether that extract was pooled from many seedlings is not stated.
- The two inclusion-list re-injections (FtsH2, FtsH5) of the same digest are encoded as technical replicates 2 and 3; they used a different MS method ('_FTSH2_inclus_DoNotPick.meth').
