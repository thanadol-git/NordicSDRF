# PXD039681-peptides annotation report

Status: REVIEW_PENDING (round 2, external reviewer)

## Size
- Rows: 6
- Columns: 32
- Digest: `d3cd3c1fbe9f75ff3ec509767935e9c5155a6031c08cd07201f586c601ebca26`
- Build tables: scratchpad/PXD039681/repair2/peptides/ (samples.tsv, technical.tsv, runs.tsv, files.json). `tools build` reproduces this SDRF byte for byte.

## Templates
ms-proteomics v2.0.0. The human template is left out: the two MOG rows are a synthetic human MOG 35-55 peptide, not a human organism-part sample. SDRF version v2.0.0.

## Sample groups
Three synthetic peptides, each run as control and MdpL:
- Neuromedin U-25, Sus scrofa: 2
- MOG 35-55, Homo sapiens: 2
- Insulin chain B oxidized, Bos taurus: 2

Factor: `factor value[experimental condition]` = control | MdpL.

## Round-1 findings and how each was resolved
| Finding (round 1, FAIL) | Resolution | Evidence |
|---|---|---|
| important search_settings: precursor/fragment tolerance not available | 10.0 ppm / 0.5 Da on rows 1, 3-6; 5.0 ppm / 0.05 Da on row 2 (runs.tsv override) | Six deposited BioPharma Compass reports, Digest method block "MS Tol." / "MS/MS Tol." |
| important search_settings: modification parameters not available | Fixed Carbamidomethyl (C) UNIMOD:4; Variable Oxidation (M) UNIMOD:35, Oxidation (W) UNIMOD:35, Dioxidation (M) UNIMOD:425, Deamidated (N) UNIMOD:7 | The same six reports, "Fixed modifications" / "Variable modifications" |
| important file_mapping: data file named the inner `.d` | comment[data file] now gives the deposited PRIDE zip names exactly (`Neuromedin_control.zip` ... `Insulin_chain_B_oxidized_and_MdpL.zip`); assay name keeps the vendor `.d` stem | files.json / pride_files_live.json; zip_contents.json marker entries |
| minor evidence_manifest: limitations | Limitations rewritten: search-setting source, Enzyme None, the extra .d in one zip | evidence.json |
| minor sample_metadata: cell type missing | characteristics[cell type] = not applicable (synthetic peptides) | paper Methods |

## File mapping
| comment[data file] | assay name (vendor run) |
|---|---|
| Neuromedin_control.zip | Neuromedin_P1-A-1_1_97 |
| Neuromedin_and_MdpL.zip | Neuromedin +_P1-A-2_1_98 |
| MOG_control.zip | MOG_P1-B-2_1_112 |
| MOG_and_MdpL.zip | MOG +_P1-B-3_1_113 |
| Insulin_chain_B_oxidized_control.zip | IOB_P1-B-4_1_115 |
| Insulin_chain_B_oxidized_and_MdpL.zip | IOB +_P1-B-5_1_116 |

## Technical
- Instrument: NT=impact II;AC=MS:1002666. Acquisition DDA (PRIDE:0000627). Dissociation CID; MS2 analyzer TOF.
- Cleavage agent: not applicable. No protease digest was applied; the search used Enzyme None. MdpL has no PSI-MS term.
- Collision energy: not available. Bruker CE is a mass-dependent table.
- Technical replicate: 1. One run per peptide and condition.

## Validation (round 2)
- parse_sdrf validate-sdrf -t ms-proteomics: exit 0, "Everything seems to be fine" (structural ontology checks only).
- convert-openms -t2: exit 0, SUCCESS (WARNINGS=0).
- structure: exit 0. check: CLEAN, 12/12 terms, exit 0. score: 100/100. rules: no finding, exit 0.
- reconcile: exit 1. The flags are organism_contradicted (Sus scrofa), instrument_contradicted (HF-X) and cleavage_agent_incomplete (Lys-C). They come from project-level PRIDE fields that describe the mixed deposit, and they are recorded as resolved conflicts in the manifest.
- schema-check: valid, 3 resolved conflicts. manifest-coverage: 17 columns, exit 0.
- Batch audit: only review_missing (major) and biolrep_all_ones (info).

## `not available`
- comment[collision energy]

## Open items
- Neuromedin_and_MdpL.zip also contains a second full acquisition directory, `B_P1-B-3_01_7056.d` (LC file "lcms 191112 seal wash"). No report links it to this study, so it is not annotated.
- Carbamidomethyl (C) Fixed reflects the configured search. The synthetic peptides were not alkylated.
- The search side could be read as MS:1001956 unspecific cleavage (Enzyme None). The annotation keeps "not applicable".
- This is a PARTIAL deposit. The L. fermentum localization MS is not in it.
- No self-review and no review-gate approve. The round-2 receipt is pending.
