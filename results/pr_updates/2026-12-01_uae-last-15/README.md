# UAE last 15 batch

Selected the 15 highest distinct accessions across `lists/uae/*.txt` on
2026-12-01. The selection and per-PXD state are in
`results/queue/2026-12-01_uae-last-15.txt`.

- 3 have local SDRFs: `PXD051250`, `PXD070849`, and `PXD078124`.
- 1 already has a community corpus SDRF: `PXD069033`.
- 11 have evidence blockers; none remain unscreened.

`results/uae/last15_source_audit.tsv` records the city-candidate evidence,
source links, and screening state for the 13 accessions requiring work. The
title field is only the excerpt stored in the earlier candidate scan.

As of 2026-12-01, `PXD050411` has a 16-row draft SDRF and an accession-bound
ProteomeXchange file manifest. Structural validation and the later online
ontology check passed (8/8 clean), but independent review failed because the
four raw files in each condition are not explicitly mapped to biological
sources. The draft is not approved. `PXD053261` has an eight-row draft that
passed structure and online checks (10/10 clean); independent review rejected
its inferred DDA acquisition term. `PXD069737` has a deposited TMT mzTab and
RAW inventory, but no channel-to-condition key was found in the records
inspected. All three are marked blocked in the queue, with their specific
evidence needs recorded alongside the drafts or source files.

`PXD070849` has a 36-row annotation covering every deposited RAW file once.
The published Methods support a pooled human dentin source, four fractionation
workflows, and DIA acquisition. Validation and independent review passed;
the hash-bound review report is `annotations/PXD070849.review.json`.

`PXD078124` has an eight-row annotation for four iPSC and four neuron DIA
runs, covering every deposited RAW file once. The sample codes and PRIDE
protocol support the cell-type mapping. Structure, template, and online
ontology validation passed, as did independent review. The source does not
resolve independent culture or donor replication, so the annotation makes no
donor-level claim. `annotations/PXD078124.review.json` records that limitation.

`PXD051730` has a PRIDE-sourced inventory of eight RAW, eight PEAK, and one
RESULT file. An eight-row draft passed deterministic validation, but independent
review rejected it because the `1-1`/`2-1` replicate relationship and
Mock/Rnase control mapping lack sample-level evidence. The draft and review are
preserved under `annotations/evidence/PXD051730/` and
`annotations/PXD051730.review.json`; the accession is blocked pending a sample
key. Public PRIDE project and file APIs are accessible with an approved
network command.

For `PXD045926`, the deposited MaxQuant summary matches 68 of 69 RAW files exactly and identifies 26 control, 26 tobacco-user, and 16 oral-cancer experiment IDs, versus the paper's 25/25/15 participants. The unmatched deposited run is `Control_02-6165.d.zip`. The `_R` meaning and acquisition category remain unverified. The accession is blocked; see `annotations/PXD045926.BLOCKED.md` and the run mapping in `annotations/evidence/PXD045926/maxquant_run_map.tsv`.

The remaining accessions have accession-checked PRIDE project and
deposited-file inventories. Their remaining source gaps are recorded per row
in `results/uae/last15_source_audit.tsv`. Published papers establish DIA for
`PXD071424` and the Pos/Neg differentiation contrast for `PXD078584`, but
do not map every deposited run to the study groups. The PXD078584 mzTab result
establishes nine TMT reporter channels for its 11 fraction runs but lacks a
channel-to-sample key, so that accession is now blocked. `PXD079661` filenames
encode tissue and treatment. Its accession lists software in the instrument
field; one embedded RAW method confirms a Bruker nanoElute/OTOF setup but
uses an unverified numeric scan mode, so DDA/DIA remains unresolved. See
`annotations/evidence/PXD079661/raw_method_inspection.md`. These records are blocked until their source gaps are resolved; see
`annotations/PXD079661.BLOCKED.md`.

For `PXD077759`, one deposited RAW archive contains a Bruker ImpacTEM/otofControl method, which conflicts with the accession's `timsTOF` instrument field. The numeric scan-mode code and run-level MS course subtypes remain unresolved; see `annotations/PXD077759.BLOCKED.md` and `annotations/evidence/PXD077759/raw_method_inspection.md`.

For `PXD052027`, the publisher's authentic supplementary DOCX contains differential-protein tables but no A/B-code-to-treatment key; an unrelated BioStudies file with the same name was excluded. The accession is blocked; see `annotations/PXD052027.BLOCKED.md`.

For `PXD071424`, the 96 isolate IDs are not mapped to the published blood, skin, and nasal groups. Both publisher supplements were checked; they contain a ROC figure and a biomarker AUC table, with no isolate key. The accession is blocked; see `annotations/PXD071424.BLOCKED.md`.

For `PXD073897`, two deposited processing archives establish the cell line
for 32 of 62 RAW files, but do not decode the letter-coded treatment groups.
The verified file mapping is saved in
`annotations/evidence/PXD073897/verified_cell_line_map.tsv`; the accession is
blocked pending a treatment and replicate key.

The title of `PXD078124` mentions metabolomics, but its [indexed project
abstract](https://www.omicsdi.org/dataset/pride/PXD078124) describes paired
proteomic and metabolomic analysis. The deposited proteomics RAW files were
checked against the accession-bound PRIDE file list.

Continue collecting accession-bound file lists and sample-level evidence, then
run the `sdrf-skills` build, validation, and independent review workflow for
each new SDRF.
