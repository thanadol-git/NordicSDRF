# PXD075810-invitro — SDRF annotation report

**Status:** Review gate PASSED (approved receipt bound to current sha256)

- SDRF: `annotations/PXD075810-invitro.sdrf.tsv` — 96 rows × 39 columns; sha256 `efb3b27ab53e4b3aed910223f189cfadef1786f26b682f463d9d9de3a4373693`
- Templates: clinical-metadata v1.0.0, ms-proteomics v1.1.0
- Sources: 24 source names; 96 data files
- Evidence manifest: `annotations/PXD075810-invitro.evidence.json` (11 claims); validation log: `annotations/PXD075810-invitro.validation.txt` (2 round(s))

## Sample groups (factor values → rows)

- PARP1 E988K | 6.3 | NT=Iodoacetamide (IAA);AC=PRIDE:0000599 | 1 h digestion (Fast): 4
- PARP1 E988K | 6.3 | NT=Iodoacetamide (IAA);AC=PRIDE:0000599 | overnight digestion (O/N): 4
- PARP1 E988K | 6.3 | NT=Iodoacetamide (IAA);AC=PRIDE:0000599 | overnight incubation of lysate, then 1 h digestion (O/N->Fast): 4
- PARP1 E988K | 6.3 | not applicable | 1 h digestion (Fast): 4
- PARP1 E988K | 6.3 | not applicable | overnight digestion (O/N): 4
- PARP1 E988K | 6.3 | not applicable | overnight incubation of lysate, then 1 h digestion (O/N->Fast): 4
- PARP1 E988K | 8.5 | NT=Iodoacetamide (IAA);AC=PRIDE:0000599 | 1 h digestion (Fast): 4
- PARP1 E988K | 8.5 | NT=Iodoacetamide (IAA);AC=PRIDE:0000599 | overnight digestion (O/N): 4
- PARP1 E988K | 8.5 | NT=Iodoacetamide (IAA);AC=PRIDE:0000599 | overnight incubation of lysate, then 1 h digestion (O/N->Fast): 4
- PARP1 E988K | 8.5 | not applicable | 1 h digestion (Fast): 4
- PARP1 E988K | 8.5 | not applicable | overnight digestion (O/N): 4
- PARP1 E988K | 8.5 | not applicable | overnight incubation of lysate, then 1 h digestion (O/N->Fast): 4
- PARP1 wild type | 6.3 | NT=Iodoacetamide (IAA);AC=PRIDE:0000599 | 1 h digestion (Fast): 4
- PARP1 wild type | 6.3 | NT=Iodoacetamide (IAA);AC=PRIDE:0000599 | overnight digestion (O/N): 4
- PARP1 wild type | 6.3 | NT=Iodoacetamide (IAA);AC=PRIDE:0000599 | overnight incubation of lysate, then 1 h digestion (O/N->Fast): 4
- PARP1 wild type | 6.3 | not applicable | 1 h digestion (Fast): 4
- PARP1 wild type | 6.3 | not applicable | overnight digestion (O/N): 4
- PARP1 wild type | 6.3 | not applicable | overnight incubation of lysate, then 1 h digestion (O/N->Fast): 4
- PARP1 wild type | 8.5 | NT=Iodoacetamide (IAA);AC=PRIDE:0000599 | 1 h digestion (Fast): 4
- PARP1 wild type | 8.5 | NT=Iodoacetamide (IAA);AC=PRIDE:0000599 | overnight digestion (O/N): 4
- PARP1 wild type | 8.5 | NT=Iodoacetamide (IAA);AC=PRIDE:0000599 | overnight incubation of lysate, then 1 h digestion (O/N->Fast): 4
- PARP1 wild type | 8.5 | not applicable | 1 h digestion (Fast): 4
- PARP1 wild type | 8.5 | not applicable | overnight digestion (O/N): 4
- PARP1 wild type | 8.5 | not applicable | overnight incubation of lysate, then 1 h digestion (O/N->Fast): 4

## Validation (last round)

- `parse_sdrf validate-sdrf` exit 0
- `sdrf-tools structure` exit 0
- `sdrf-tools check` exit 1
- `sdrf-tools reconcile` exit 0
- `sdrf-tools schema-check` exit 0
- `sdrf-tools manifest-coverage` exit 0

## Independent review
- Verdict: **PASS** (reviewer: fresh-context subagent, `sdrf-adversarial-review`), artifact sha256 `efb3b27ab53e4b3aed910223f189cfadef1786f26b682f463d9d9de3a4373693`
- Remaining findings:
  - [minor] comment[technical replicate] / characteristics[biological replicate], all rows: Methods describe a single reaction workflow split 4x3. The Nature article and SI could not be fetched (login redirect).
  - [minor] comment[sdrf template] NT=clinical-metadata; manifest claim on templates: characteristics[genotype] is defined only in the single-cell, invertebrates and clinical-metadata templates. The SDRF has no exposure duration column.
  - [minor] characteristics[ph] / factor value[ph]: TERMS.tsv ph row (metaproteomics, soil, water).
  - [minor] comment[reduction reagent]: methods.docx in vitro section.
  - [minor] comment[cleavage agent details]: mqpar.xml enzymes.

## Values left as `not available`

- none

## Open items / limitations

- PARP1-Ctrl = wild-type PARP1 is read from the file token against 'PARP1 or PARP1 E988K' in the methods.
- ON-prot = O/N->Fast and ON-pep = O/N are mapped by meaning (protein-level vs peptide-level overnight exposure); the files do not spell out the Methods labels.
- Whether the four files per condition come from four separate PARP1 reactions or from one split reaction is not stated (Supplementary Fig. S9 legend not available locally); they are recorded as technical replicates 1-4 of one condition with biological replicate 1.
- Organism Homo sapiens refers to the recombinant protein sequence; the expression host is not stated.
- Known tool behaviour: sdrf-tools check reports 'ADP-Ribosyl' (UNIMOD:213) as hallucinated, although it is the exact UNIMOD label (verified in OLS; same flag in companion PXD070310). reconcile reports Lys-C as unsupported by the PRIDE record; Lys-C is cited from methods.docx. convert-openms warns that Acetyl Protein N-term has no TA.
