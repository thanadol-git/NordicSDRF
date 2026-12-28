# PXD046954-etanercept-ctrl annotation report

- PXD: PXD046954
- Stem: PXD046954-etanercept-ctrl
- Review status: REVIEW_PENDING_EXTERNAL
- Model ID: Composer
- SDRF: `annotations/PXD046954-etanercept-ctrl.sdrf.tsv` (1 row, 29 columns)
- Templates: `ms-proteomics@2.0.0`, `human@1.1.0`
- SDRF version: v2.0.0
- Organism analysed on this row: Homo sapiens (Etanercept). PRIDE lists Homo sapiens; the title is about Streptococcus oralis MdpS. Autoproteolysis and localization, which analysed S. oralis material, are blocked.

## Design

The deposit mixes three experiments. Broadcasting one organism, instrument, enzyme, or acquisition method across all files would be wrong, so only the Etanercept control is annotated here.

| group | files | status |
|---|---|---|
| Etanercept control (no MdpS) | 1 | annotated |
| Etanercept + MdpS, with and without pre-deglycosylation | 2 | blocked: MdpS has no PSI-MS cleavage term |
| MdpS autoproteolysis 0/2/4/8/16/24 h | 6 | blocked: MS1-only acquisition has no PRIDE:0000659 descendant |
| Cell localization | 0 RAW | blocked: RAW files not deposited |

Sample group on this file: one synthetic human fusion protein, Etanercept, incubated without MdpS.

## File mapping

PRIDE RAW entries are zip wrappers. Zip central directories give the inner Bruker `.d` names. This SDRF uses `Intact Etanercept Ctrl_P1-C-1_1_10765.d`. `.mgf` peak lists inside the zips were not used as data files.

## Validation

- `parse_sdrf validate-sdrf -t ms-proteomics -t human`: exit 0, warning that `comment[technical replicate]` is absent (replicate injections not stated; no placeholder 1).
- `sdrf-tools structure`: exit 0.
- `parse_sdrf convert-openms`: exit 0 with warnings (no technical replicate; no factors).
- `sdrf-tools rules`: exit 0.
- `sdrf-tools reconcile`: exit 0 with two MAJOR notes. The project protocol names Q Exactive HF-X and trypsin for the undeposited localization experiment. This row keeps impact II and `not applicable` cleavage from the Etanercept control methods and RAW header.

## Reserved and open values

- `characteristics[age]`: `not available` (no donor).
- `characteristics[organism part]`, `disease`, `sex`, `ancestry category`, `individual`: `not applicable` (recombinant pharmaceutical protein).
- `comment[cleavage agent details]`: `not applicable` (intact control, no digest).
- `comment[technical replicate]`: omitted.
- No factor column: this file has one condition.

## Limitations

See `annotations/PXD046954-etanercept-ctrl.evidence.json` and `annotations/PXD046954.BLOCKED.md`.

External reviewer hand-off: evidence manifest, provenance `annotate` entry, and `review-gate track` are in place. Review was not dispatched.

## Contribution

Not recommended until independent review passes. Do not contribute a file that omits blocked deposited runs without curator review.
