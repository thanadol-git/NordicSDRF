# PXD042229-postmortem — SDRF annotation report

**Status:** Review gate PASSED (approved receipt bound to current sha256)

- SDRF: `annotations/PXD042229-postmortem.sdrf.tsv` — 21 rows × 32 columns; sha256 `c4509f2126f015568282bc3392a4777bab3ce15bde46c1809bb7473759cc7d36`
- Templates: ms-proteomics@v1.1.0, human@v1.1.0
- Sources: 7 source names; 21 data files
- Evidence manifest: `annotations/PXD042229-postmortem.evidence.json` (10 claims); validation log: `annotations/PXD042229-postmortem.validation.txt` (1 round(s))

## Sample groups (factor values → rows)

- Alzheimer disease: 12
- normal: 9

## Validation (last round)

- `parse_sdrf validate-sdrf` exit 0
- `sdrf-tools structure` exit 0
- `sdrf-tools check` exit 0
- `sdrf-tools reconcile` exit 0
- `sdrf-tools schema-check` exit 0
- `sdrf-tools manifest-coverage` exit 0

## Independent review
- Verdict: **PASS** (reviewer: fresh-context subagent, `sdrf-adversarial-review`), artifact sha256 `c4509f2126f015568282bc3392a4777bab3ce15bde46c1809bb7473759cc7d36`
- Remaining findings:
  - [minor] file: characteristics[cell type] (absent): sample-metadata 1.0.0 marks it recommended; bulk tissue has no single cell type. Optional fix: add characteristics[cell type] = 'not applicable' on all rows.
  - [minor] characteristics[disease] / factor value[disease] rows 1-9 (samples 1-3): The donor cannot be tied to sample 1, 2 or 3, and the authors treat all three as non-demented controls; the manifest already records this limitation. No change required; optionally add a free-text comment column noting that one control donor had a cerebrovascular accident.
  - [minor] annotations/PXD042229-postmortem.evidence.json claims[1]: Reviewer per-run reproduction (21/21 runs map to the claimed label, r 0.77-0.92, runner-up <=0.43; optimal permutation unique at group level) strengthens the inference. Optional: add the per-run result and the PRIDE SHA-1 of the PD table to the manifest.

## Values left as `not available`

- characteristics[age]
- characteristics[ancestry category]
- characteristics[individual]
- characteristics[sex]

## Open items / limitations

- The sample-to-group map is an inference from abundance correlation (deposited PD table vs Table S3), not a stated crosswalk; the margin between best and runner-up r (>=0.55) makes it unambiguous.
- One of the three controls is listed in Table S6 as 'Control with cerebrovascular accident' (F, 85, Braak 2 B); which of samples 1-3 it is cannot be determined, so all three are 'normal' (non-demented, no AD diagnosis).
- Sex, age and individual are not available per sample because Table S6 carries no IDs (donors: AD F69, F70, M56, M69; controls F85, M93, F75).
- reconcile may flag disease on these runs because the file names (AD_HumBr_*) carry 'AD' for every run; the prefix names the project, not the group.
- reconcile MINOR cleavage_agent_unsupported: PRIDE omits the enzymes; the paper methods name LysC then Trypsin.
- The RAW method file name contains '1ug' while the protocol states two micrograms injected; characteristics[mass] is not recorded.
- organism part 'hippocampal formation' (UBERON:0002421, exact OLS4 label; 'hippocampus' is its synonym).
- reconcile MAJOR organism_part_from_cultured_material is a false positive triggered by 'iPSC' in the shared PRIDE project text; these runs are post-mortem hippocampal tissue from the Netherlands Brain Bank.
