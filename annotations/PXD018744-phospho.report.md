# PXD018744-phospho — SDRF annotation report

**Status:** Review gate PASSED (approved receipt bound to current sha256)

- SDRF: `annotations/PXD018744-phospho.sdrf.tsv` — 31 rows × 48 columns; sha256 `aef538d7534fcb453ef1fa3c0728b29c06064cd05df807a54e991f3f4160d1cd`
- Templates: ms-proteomics + human + dia-acquisition v1.1.0
- Sources: 31 source names; 31 data files
- Evidence manifest: `annotations/PXD018744-phospho.evidence.json` (11 claims); validation log: `annotations/PXD018744-phospho.validation.txt` (1 round(s))

## Sample groups (factor values → rows)

- anti-NOTCH1 antibody OMP52M51, acute treatment, 4 days before sacrifice | PDTALL19: 5
- anti-NOTCH1 antibody OMP52M51, weekly until disease progression | PDTALL11: 6
- anti-NOTCH1 antibody OMP52M51, weekly until disease progression | PDTALL19: 5
- rituximab (control antibody), acute treatment, 4 days before sacrifice | PDTALL19: 5
- rituximab (control antibody), weekly until disease progression | PDTALL11: 5
- rituximab (control antibody), weekly until disease progression | PDTALL19: 5

## Validation (last round)

- `parse_sdrf validate-sdrf` exit 0
- `sdrf-tools structure` exit 0
- `sdrf-tools check` exit 0
- `sdrf-tools reconcile` exit 1
- `sdrf-tools schema-check` exit 0
- `sdrf-tools manifest-coverage` exit 0

## Independent review
- Verdict: **PASS** (reviewer: fresh-context subagent, `sdrf-adversarial-review`), artifact sha256 `aef538d7534fcb453ef1fa3c0728b29c06064cd05df807a54e991f3f4160d1cd`
- Remaining findings:
  - [minor] characteristics[treatment] / factor value[treatment], all rows: Paper Methods: both antibodies administered weekly at 20 mg/kg i.p.; the acute-arm dose is not stated separately.
  - [minor] characteristics[treatment], all rows: validate-sdrf warnings for all 4 treatment strings.
  - [minor] characteristics[developmental stage], PDTALL19 rows: UBERON:0034919 definition; Supplementary Data 1: PDTALL19 16 years old.
  - [minor] characteristics[organism part], all rows: Paper: cells obtained from the splenocyte population; primary cells from the bone marrow of newly diagnosed pediatric patients.
  - [minor] comment[instrument], comment[collision energy], scan window and isolation width columns, all rows: Manifest raw-headers source. All 31 files share the 20200701_EXPL5_Evo2_GF_SA_60spd_DIA_Phos prefix, which is consistent with one method.
  - [minor] file: files.json: 312 RAW = 31 Phos DIA + 62 Prot DIA + 219 TMT.

## Values left as `not available`

- characteristics[ancestry category]
- characteristics[sex]
- comment[fragment mass tolerance]
- comment[precursor mass tolerance]

## Open items / limitations

- Scope: only the 93 DIA runs of dataset 3 (PDX) are annotated. The 219 TMT DDA runs (T-ALL cell line panel TMT6 proteome/phospho, DND-41 TMT10 proteome/phospho) are not annotated: the record does not give the TMT channel-to-sample map.
- Proteome and phosphoproteome runs of the same mice are split into two sibling SDRFs (PXD018744.sdrf.tsv: 62 proteome runs; PXD018744-phospho.sdrf.tsv: 31 phospho runs). They share source names because the phospho samples are enrichments of the same digests; one file would repeat the (source, biological replicate, technical replicate, fraction, label) coordinate.
- Group assignment (PDX, antibody, acute vs long-term) is read from file-name tokens (aN1 = anti-NOTCH1, RTX = rituximab, AT = acute treatment), whose abbreviations match the paper text; no separate sample sheet is deposited. Mouse index (0-5 or A-E) is the per-group biological replicate.
- Long-term treatment duration per mouse is not given (until disease progression; resistance appeared after 43 days for PDTALL19 and 80 days for PDTALL11), so no exposure-duration column is used. The acute-arm dose is not stated separately.
- Developmental stage 'juvenile stage' rests on 'pediatric patients' and patient ages 6 and 16 years; patient sex is not reported.
- RAW headers were read for one proteome and one phospho run; instrument and DIA window settings are assumed shared by all runs of the same method (method names 30SPD_DIA-prot_15k2s-MS1-361-1033 and 21min_DIA-phos_15k2s-MS2-472-1143 match the file-name SPD tags).
- Deamidation (NQ) is applied to both proteome and phospho searches: the paper lists it among DIA settings without restricting it to proteome.
- Tool false positives: convert-openms aborts on 'not available' precursor tolerance. reconcile reports labelled_annotated_as_label_free (record quantification method TMT) and instrument_contradicted (protocol names Q Exactive HF-X): both refer to Dataset-1/2 TMT runs, which are not in these files. The record says Dataset-3 was analyzed as single-shot on the Evosep One with an Orbitrap Exploris 480, and the RAW headers of the DIA runs name Orbitrap Exploris 480; the paper says Single-shot label-free samples were analyzed on the Evosep One system.
