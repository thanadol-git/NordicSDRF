# PXD039681-peptides annotation report

Status: REVIEW_PENDING_EXTERNAL

## Size
- Rows: 6
- Columns: 26
- Digest: `1398923aa8b5488ef4e702856d57e0cfe201497789b3b97d49195fbac22ccf58`

## Templates
ms-proteomics v2.0.0. Human template is omitted: two runs are synthetic human MOG 35-55 peptide, not a human organism-part sample. SDRF version v2.0.0.

## Sample groups
Three synthetic peptides, each control vs MdpL:
- Neuromedin U-25, Sus scrofa: 2
- MOG 35-55, Homo sapiens: 2
- Insulin chain B oxidized, Bos taurus: 2

Factor: `factor value[experimental condition]` = control | MdpL.

characteristics[organism part] is `not applicable` (synthetic peptide). characteristics[material type] is `synthetic`. PRIDE lists Homo sapiens only; the deposited Neuromedin sequence is porcine and IOB is bovine insulin chain B.

## File mapping
Six deposited zips map to the inner vendor `.d` directories:
- Neuromedin_control.zip → Neuromedin_P1-A-1_1_97.d
- Neuromedin_and_MdpL.zip → Neuromedin +_P1-A-2_1_98.d
- MOG_control.zip → MOG_P1-B-2_1_112.d
- MOG_and_MdpL.zip → MOG +_P1-B-3_1_113.d
- Insulin_chain_B_oxidized_control.zip → IOB_P1-B-4_1_115.d
- Insulin_chain_B_oxidized_and_MdpL.zip → IOB +_P1-B-5_1_116.d

comment[data file] names the `.d` directory, not the zip and not `.mgf`. Peak-list contents inside the zip are not used as data files.

## Technical
- Instrument: NT=impact II;AC=MS:1002666 from Bruker methods and the protocol.
- Acquisition: NT=Data-dependent acquisition;AC=PRIDE:0000627 (MSMSAuto DDA).
- Dissociation: CID; ms2 analyzer TOF.
- Cleavage agent: not applicable. These runs map intact peptide hydrolysis; MdpL has no PSI-MS cleavage term and is not annotated as a search enzyme.
- Collision energy, tolerances and modifications: not available. Bruker CE is a mass table (~23-65); no search-parameter export was deposited.

## Validation
- parse_sdrf validate-sdrf: exit 0, warning that comment[technical replicate] is missing (unknown; no placeholder 1). Ontology extras missing, structural only.
- structure: exit 0
- convert-openms: exit 1, Cannot read precursor mass tolerance: not available. Sentinel kept.
- reconcile: exit 1, organism_contradicted Sus scrofa, instrument_contradicted impact II vs protocol HF-X, cleavage_agent_incomplete missing Lys-C. These three findings are the mixed-deposit project record; this sibling keeps the analysed peptide organism, Impact II and not applicable cleavage.
- rules: exit 0
- check: CLEAN, exit 0
- schema-check: valid, 3 resolved conflicts
- manifest-coverage: 13 columns, exit 0

## Review
REVIEW_PENDING_EXTERNAL. Provenance entries[0] annotate by sdrf-annotate / Composer. Review-gate track pending missing-review-receipt. No dispatch, no approve.

## `not available`
- comment[collision energy]
- comment[precursor mass tolerance]
- comment[fragment mass tolerance]
- comment[modification parameters]

## Open items
See annotations/PXD039681-peptides.evidence.json limitations. Technical replicate unknown. PARTIAL deposit. L. fermentum localization MS is not in this deposit. QC structural ontology flags bare `label free sample`; format-rules keep that label form.
