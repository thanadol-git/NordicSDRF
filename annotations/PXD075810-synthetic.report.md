# PXD075810-synthetic — SDRF annotation report

**Status:** Review gate PASSED (approved receipt bound to current sha256)

- SDRF: `annotations/PXD075810-synthetic.sdrf.tsv` — 228 rows × 43 columns; sha256 `f1b967570c39fb990d4354fa36a6286f49ad057a8c6247c30e18fc0e09dc5b02`
- Templates: clinical-metadata v1.0.0, ms-proteomics v1.1.0
- Sources: 37 source names; 228 data files
- Evidence manifest: `annotations/PXD075810-synthetic.evidence.json` (12 claims); validation log: `annotations/PXD075810-synthetic.validation.txt` (2 round(s))

## Sample groups (factor values → rows)

- GST-Af1521 K35E/Y145R | 23 °C | 6.3 | 0 minute | not applicable: 6
- GST-Af1521 K35E/Y145R | 23 °C | 6.3 | 180 minute | not applicable: 6
- GST-Af1521 K35E/Y145R | 23 °C | 6.3 | 180 minute | sample enrichment: 6
- GST-Af1521 K35E/Y145R | 23 °C | 6.3 | 45 minute | sample enrichment: 6
- GST-Af1521 K35E/Y145R | 23 °C | 8.5 | 0 minute | not applicable: 6
- GST-Af1521 K35E/Y145R | 23 °C | 8.5 | 180 minute | not applicable: 6
- GST-Af1521 K35E/Y145R | 23 °C | 8.5 | 180 minute | sample enrichment: 6
- GST-Af1521 K35E/Y145R | 23 °C | 8.5 | 45 minute | sample enrichment: 6
- GST-Af1521 K35E/Y145R | 4 °C | 6.3 | 0 minute | not applicable: 6
- GST-Af1521 K35E/Y145R | 4 °C | 6.3 | 180 minute | not applicable: 6
- GST-Af1521 K35E/Y145R | 4 °C | 6.3 | 180 minute | sample enrichment: 6
- GST-Af1521 K35E/Y145R | 4 °C | 6.3 | 45 minute | not applicable: 6
- GST-Af1521 K35E/Y145R | 4 °C | 6.3 | 45 minute | sample enrichment: 6
- GST-Af1521 K35E/Y145R | 4 °C | 8.5 | 0 minute | not applicable: 6
- GST-Af1521 K35E/Y145R | 4 °C | 8.5 | 180 minute | not applicable: 6
- GST-Af1521 K35E/Y145R | 4 °C | 8.5 | 180 minute | sample enrichment: 6
- GST-Af1521 K35E/Y145R | 4 °C | 8.5 | 45 minute | not applicable: 6
- GST-Af1521 K35E/Y145R | 4 °C | 8.5 | 45 minute | sample enrichment: 6
- GST-Af1521 wild type | 23 °C | 6.3 | 0 minute | not applicable: 6
- GST-Af1521 wild type | 23 °C | 6.3 | 180 minute | not applicable: 6
- GST-Af1521 wild type | 23 °C | 6.3 | 180 minute | sample enrichment: 6
- GST-Af1521 wild type | 23 °C | 6.3 | 45 minute | sample enrichment: 6
- GST-Af1521 wild type | 23 °C | 8.5 | 0 minute | not applicable: 6
- GST-Af1521 wild type | 23 °C | 8.5 | 180 minute | not applicable: 6
- GST-Af1521 wild type | 23 °C | 8.5 | 180 minute | sample enrichment: 6
- GST-Af1521 wild type | 23 °C | 8.5 | 45 minute | sample enrichment: 6
- GST-Af1521 wild type | 4 °C | 6.3 | 0 minute | not applicable: 6
- GST-Af1521 wild type | 4 °C | 6.3 | 180 minute | not applicable: 6
- GST-Af1521 wild type | 4 °C | 6.3 | 180 minute | sample enrichment: 6
- GST-Af1521 wild type | 4 °C | 6.3 | 45 minute | not applicable: 6
- GST-Af1521 wild type | 4 °C | 6.3 | 45 minute | sample enrichment: 6
- GST-Af1521 wild type | 4 °C | 8.5 | 0 minute | not applicable: 6
- GST-Af1521 wild type | 4 °C | 8.5 | 180 minute | not applicable: 6
- GST-Af1521 wild type | 4 °C | 8.5 | 180 minute | sample enrichment: 6
- GST-Af1521 wild type | 4 °C | 8.5 | 45 minute | not applicable: 6
- GST-Af1521 wild type | 4 °C | 8.5 | 45 minute | sample enrichment: 6
- untreated stock control | not applicable | not applicable | not applicable | not applicable: 12

## Validation (last round)

- `parse_sdrf validate-sdrf` exit 0
- `sdrf-tools structure` exit 0
- `sdrf-tools check` exit 1
- `sdrf-tools reconcile` exit 0
- `sdrf-tools schema-check` exit 0
- `sdrf-tools manifest-coverage` exit 0

## Independent review
- Verdict: **PASS** (reviewer: fresh-context subagent, `sdrf-adversarial-review`), artifact sha256 `f1b967570c39fb990d4354fa36a6286f49ad057a8c6247c30e18fc0e09dc5b02`
- Remaining findings:
  - [minor] comment[modification parameters] (4th column), all rows: skyline_DS1R/DS2R_settings.txt static Carbamidomethyl (C); methods list 4 peptide sequences without C; methods analysis text names only amidation, ADPr, kynurenin. Harmless for reanalysis, so not blocking; dropping it would align with the treatment of the equally default Skyline Trypsin enzyme.
  - [minor] comment[modification parameters] Amidated: methods: 'C-terminal amidation was set as a fixed peptide modification'; all four sequences are '-amidated'.
  - [minor] characteristics[temperature], characteristics[ph]: TERMS.tsv usage: metaproteomics, human-gut, soil, water; README 'Extending Templates' permits ontology-named custom columns.
  - [minor] comment[sdrf template] NT=clinical-metadata: Validation passes with and without it; consider declaring ms-proteomics only and keeping exposure duration as a custom column, and correct the manifest wording.
  - [minor] characteristics[treatment] / factor value[treatment] stock-control rows: clinical-metadata.yaml documentation: 'Use untreated for controls.'
  - [minor] source name 'ADPr peptide mix, untreated stock control': methods 'used for all experiments'; Skyline documents each contain Stock-control_01-06.

## Values left as `not available`

- comment[fragment mass tolerance]
- comment[precursor mass tolerance]

## Open items / limitations

- Ctrl = wild-type GST-Af1521 is read from the file token and the WT-vs-mutant design; the file names never say 'WT'.
- The untreated stock control is one material measured in both series; it is one source with technical replicates 1-6 (DS1R) and 7-12 (DS2R).
- characteristics[temperature] / [ph] (TERMS usage: environmental templates) are used for the in-tube incubation conditions; exposure duration is the Af1521 incubation time.
- Amidated C-term: PRIDE text says fixed, the Skyline document flags it variable; recorded as Fixed per the authors' text (all 16 listed sequences carry the C-terminal [-1]).
- Carbamidomethyl (C) is listed as a static mod in the Skyline documents although the peptides have no Cys.
- Two RAW files (DS1R Mut_23C_pH8_180m_06, DS2R Ctrl_04C_pH6_045m_W_02) are only 4096 bytes on the PRIDE FTP; their headers give the EThcD method but no instrument model string. Instrument follows the other files.
- Precursor/fragment tolerances are 'not available'; convert-openms may abort on them (known tool behaviour).
- Known tool behaviour: sdrf-tools check reports 'ADP-Ribosyl' (UNIMOD:213), 'Amidated' (UNIMOD:2) and 'Trp->Kynurenin' (UNIMOD:351) as hallucinated; all three are exact UNIMOD labels verified in OLS (the same check flag appears for ADP-Ribosyl in the companion PXD070310). reconcile reports cleavage_agent_incomplete because the PRIDE record names trypsin for DS3R/DS4R; DS1R/DS2R are undigested synthetic peptides. convert-openms aborts on the not-available tolerances.
