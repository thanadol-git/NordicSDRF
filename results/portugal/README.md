# Portugal smallest-10 batch

Selected from PRIDE's Portugal search and the repository's Portugal lists. Projects
already represented in the community corpus or local annotations were excluded;
country or submitter affiliation was checked in each project record. The remaining
vendor-spectrum datasets were ranked by the sum of deposited RAW-file bytes,
including `.wiff.scan` companions. See `smallest10_batch.tsv` for the fixed order,
file counts, sizes and current disposition.

PXD012419 was excluded because PRIDE already deposits
`PXD012419_community_annotated.sdrf.tsv`; PXD064230 is the replacement tenth
dataset. Selection code: `scripts/batches/select_portugal_smallest10.py`.

## Reviewed SDRF

- **PXD027009:** 6 rows, 3 pooled starfish coelomic-epithelium samples with
  paired IDA and SWATH acquisitions. All 6 WIFF files and 6 scan companions are
  mapped. `parse_sdrf` validation, source reconciliation and the independent
  adversarial review pass. Review hash:
  `211c837ce8ec7b31fac256a34e26e1d54a719a1248b2bcbcaf61cac0deb42225`.
  See `sandbox/PXD027009/independent_review.json`.

## Unapproved sandbox drafts

- **PXD010355:** two THP-1 PICS library runs are mapped and machine-valid. Two
  independent review rounds failed: the first identified missing Cellosaurus,
  donor disease and N-terminal thioacylation metadata, which were added; the
  second identified donor age, sex and blood origin recorded by Cellosaurus/PRIDE.
  The local reconciliation heuristic flags blood for cultured material, so the
  source interpretation needs resolution before approval. Draft and both review
  reports are in `sandbox/PXD010355/`.
- **PXD048453:** eight M1/M2c macrophage secretome runs, including their scan
  companions, are mapped and machine-valid. The first independent review
  rejected omitted scan companions and SWATH marked as a technical repeat. The
  second rejected separate IDA and SWATH source names for the same sample. The
  build tool rejects a shared source with both methods at technical replicate 1
  because their fraction-1 coordinates collide. The draft and both review
  reports are in `sandbox/PXD048453/`; it is not approved.

## Source-limited projects

- **PXD008620:** three pericardial-fluid patient samples and multiple
  fractionation methods are described, but C/D/I/J and Orbitrap file names are
  not linked to patient IDs and preparation arms.
- **PXD014887:** three hBMSC secretome biological replicates are described, but
  B1/B2/B3 and PoolB/PoolN file identities are not explained by a deposited key.
- **PXD003078:** the two shewasin enzymes and trypsin/GluC libraries are
  described, but the seven WIFF file names do not identify their assignments.
- **PXD003653:** rat-cortex acetone, TCA/acetone and no-precipitation preparations
  are described, but the deposited IDA fraction set is incomplete and its
  crosswalk to the nine SWATH runs is not explicit.
- **PXD006329:** native/synthetic cardosin B and two libraries are described,
  but NCB/BWO abbreviations are not formally mapped to them.
- **PXD023969:** bait variants, pools, exclusion-list library runs and individual
  SWATH runs are described, but no deposited sample key maps all 20 WIFF files to
  source material and processing stage.
- **PXD064230:** PRIDE deposits `Sample_list_muscle_PRIDE.xlsx` for the five
  TMT 6-plex runs. The sample/channel map is required to annotate them; PRIDE's
  FTP host refused the connection and the streaming endpoint returned HTTP 500
  when the file was requested on 2026-12-04.

Project and file-list records are cached under ignored `scratchpad/<PXD>/`.
Source endpoints follow `https://www.ebi.ac.uk/pride/ws/archive/v2/projects/<PXD>`
and `.../projects/<PXD>/files?page=0&pageSize=1000`. No missing biological
assignments were inferred from abbreviations alone.
