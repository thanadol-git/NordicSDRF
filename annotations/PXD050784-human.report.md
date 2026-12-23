# PXD050784-human — SDRF annotation report

**Status:** Review gate PASSED (approved receipt bound to current sha256)

- SDRF: `annotations/PXD050784-human.sdrf.tsv` — 288 rows × 51 columns; sha256 `3cc2bbc41806a0e5b40c3b0f13ae573ea197fbe82075acb6482c7571ea0ef1b4`
- Templates: ms-proteomics + human + cell-lines + dia-acquisition v1.1.0 + clinical-metadata v1.0.0
- Sources: 72 source names; 288 data files
- Evidence manifest: `annotations/PXD050784-human.evidence.json` (17 claims); validation log: `annotations/PXD050784-human.validation.txt` (2 round(s))

## Sample groups (factor values → rows)

- 4-hydroxytamoxifen | 0.1 mM | HeLa: 4
- 4-hydroxytamoxifen | 0.1 mM | HepG2: 4
- 5-fluorouracil | 0.2 mM | HeLa: 4
- 5-fluorouracil | 0.2 mM | HepG2: 4
- 5-fluorouracil | 1 mM | HeLa: 4
- RMC-4550 | 0.1 mM | HeLa: 4
- RMC-4550 | 0.1 mM | HepG2: 4
- SHP099 | 0.1 mM | HeLa: 4
- SHP099 | 0.1 mM | HepG2: 4
- acetaminophen | 1 mM | HeLa: 4
- acetaminophen | 1 mM | HepG2: 4
- acetaminophen | 10 mM | HeLa: 4
- acetaminophen | 10 mM | HepG2: 4
- acetylsalicylic acid | 1 mM | HeLa: 4
- acetylsalicylic acid | 1 mM | HepG2: 4
- acetylsalicylic acid | 10 mM | HeLa: 4
- acetylsalicylic acid | 10 mM | HepG2: 4
- afatinib | 0.1 mM | HeLa: 4
- afatinib | 0.1 mM | HepG2: 4
- carbamazepine | 0.1 mM | HeLa: 4
- carbamazepine | 0.1 mM | HepG2: 4
- carbamazepine | 1 mM | HeLa: 4
- carbamazepine | 1 mM | HepG2: 4
- cobimetinib | 0.1 mM | HeLa: 4
- cobimetinib | 0.1 mM | HepG2: 4
- diclofenac | 0.1 mM | HeLa: 4
- diclofenac | 0.1 mM | HepG2: 4
- diclofenac | 1 mM | HeLa: 4
- diclofenac | 1 mM | HepG2: 4
- dimethyl fumarate | 0.2 mM | HeLa: 4
- dimethyl fumarate | 0.2 mM | HepG2: 4
- dimethyl fumarate | 1 mM | HeLa: 4
- dimethyl sulfoxide | not available | HeLa: 8
- dimethyl sulfoxide | not available | HepG2: 8
- docetaxel | 0.1 mM | HeLa: 4
- docetaxel | 0.1 mM | HepG2: 4
- doxorubicin | 0.1 mM | HeLa: 4
- doxorubicin | 0.1 mM | HepG2: 4
- etoposide | 0.1 mM | HeLa: 4
- etoposide | 0.1 mM | HepG2: 4
- ibuprofen | 1 mM | HeLa: 4
- ibuprofen | 1 mM | HepG2: 4
- ibuprofen | 10 mM | HeLa: 4
- ibuprofen | 10 mM | HepG2: 4
- lomustine | 0.1 mM | HeLa: 4
- lomustine | 0.1 mM | HepG2: 4
- metformin | 1 mM | HeLa: 4
- metformin | 1 mM | HepG2: 4
- metformin | 10 mM | HeLa: 4
- metformin | 10 mM | HepG2: 4
- methapyrilene | 0.1 mM | HeLa: 4
- methapyrilene | 0.1 mM | HepG2: 4
- methapyrilene | 1 mM | HeLa: 4
- methapyrilene | 1 mM | HepG2: 4
- naproxen | 0.1 mM | HeLa: 4
- naproxen | 1 mM | HeLa: 4
- nimesulide | 0.1 mM | HeLa: 4
- nimesulide | 0.1 mM | HepG2: 4
- nimesulide | 1 mM | HeLa: 4
- nimesulide | 1 mM | HepG2: 4
- palbociclib | 0.1 mM | HeLa: 4
- palbociclib | 0.1 mM | HepG2: 4
- valproic acid | 1 mM | HeLa: 4
- valproic acid | 1 mM | HepG2: 4
- valproic acid | 10 mM | HeLa: 4
- valproic acid | 10 mM | HepG2: 4
- water | not available | HeLa: 8
- water | not available | HepG2: 8

## Validation (last round)

- `parse_sdrf validate-sdrf` exit 0
- `sdrf-tools structure` exit 0
- `sdrf-tools check` exit 0
- `sdrf-tools reconcile` exit 1
- `sdrf-tools schema-check` exit 0
- `sdrf-tools manifest-coverage` exit 0

## Independent review
- Verdict: **PASS** (reviewer: fresh-context subagent, `sdrf-adversarial-review`), artifact sha256 `3cc2bbc41806a0e5b40c3b0f13ae573ea197fbe82075acb6482c7571ea0ef1b4`
- Remaining findings:
  - [minor] annotations/PXD050784-human.evidence.json limitations (pilot subset c): Results: 'we compared 30-minute centrifugation ... with 0.45 µm ... filter plate on TPP-PISA samples treated with DMSO or Staurosporine (Fig., Supplementary Data 2)'. Optional: check Supplementary Data 2 and the SI; if they name the lysate, consider a pilot SDRF later.
  - [minor] annotations/PXD050784-human.evidence.json limitations (pilot subsets a, b): Methods: 'DDA raw files ... analyzed by MaxQuant ... searched against the human UniProt FASTA database (UP000005640)'.
  - [minor] column characteristics[ancestry category] (absent): human template v1.1.0 recommends HANCESTRO ancestry; score 99/100.

## Values left as `not available`

- characteristics[dose]
- comment[fragment mass tolerance]
- comment[precursor mass tolerance]
- factor value[dose]

## Open items / limitations

- Replicate wells are aliquots of a single lysate per cell line or organ that were drug-treated, heated and digested separately; they are recorded as technical replicates under one source per condition, with biological replicate 1. The paper calls them 'replicates (n = 4)'.
- Known tool false positives: parse_sdrf warns that some drug names (e.g. RMC-4550, SHP099) are not in CHEBI/NCIT/EFO; these are research compounds without a ChEBI term. convert-openms aborts on 'not available' tolerances.
- Instrument, DIA and 27% NCE were checked on 9 RAW headers (one per acquisition series), not on every file.
- HepG2-folder files are named 'HELA'; folder name and the HepG2 FileList are used as the cell identity.
- Vehicle (DMSO, water) concentration is not stated; dose not available.
- sdrf-tools reconcile flags labelled_annotated_as_label_free because the PRIDE record lists TMT (PRIDE:0000314) next to label-free quantification. TMT applies only to 20 of the 45 excluded pilot runs (see the pilot limitation); every annotated run here is label-free DIA (paper: 'a streamlined label-free workflow'; RAW headers show DIA scans). Reconcile also notes PRIDE never names the enzymes; Lys-C and trypsin come from the paper methods.
- Pilot_experiments.zip (45 RAW; member list in annotations/evidence/PXD050784/Pilot_experiments_ziplist.txt) is in no SDRF. Reasons by subset: (a) '1 - TMT TPP vs PISA/': 20 TMT runs on Q Exactive HF-X (TMT_IBM, TMT_MIX_1-4(+REDO), TMT_TPP_DMSO/STAURO_1-4 with _B/_REDO). No TMT channel-to-temperature or channel-to-condition map is deposited, and the methods give only the temperature lists. (b) same folder: 6 label-free DDA runs U2OS_IBM_LFQ_CONTROL_1-3 / STAURO_1-3 (2018, Q Exactive HF-X). Their source material cannot be confirmed: the file-name token says U2OS, but the paper names only HeLa and HepG2 cell lines and the PRIDE record lists no U2OS. Staurosporine concentration and heating scheme are not stated for them. (c) '2 - Filter vs Centrifuge test/': 19 label-free DIA runs on Orbitrap Lumos. File info.txt (annotations/evidence/PXD050784/Pilot_FilterVsCentrifuge_File_info.txt) maps every file to DMSO or Staurosporine treated x Centrifuge / 0.45um Filter soluble / insoluble fraction. But no file, header or paper sentence states which lysate (cell line or rat organ) was used, so organism and sample cannot be filled without guessing. No pilot SDRF was created.
- Scan window 361-1033 m/z and isolation window 13.7 m/z were read from RAW headers of one run per human acquisition series (5 series, 3 method files) and match the paper; they are assumed for the other runs of each series.
