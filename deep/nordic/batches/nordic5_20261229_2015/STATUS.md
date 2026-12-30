# nordic5_20261229_2015 — status

Inspect batch (published `datasets/` SDRFs flagged `duplicate_row_coordinate` / `techrep_varies_within_file`). All five claimed on #8722.

| PXD | Outcome | BigBio |
|-----|---------|--------|
| PXD015874 | Real defect: shared EB/hFF/"pooled standard" sources with techrep alternating per fraction. Techrep 1; EB/hFF per line; H9-80→HS980; empty channel 131 rows removed; per-channel TMT terms; search parameters; round 2 added cell type / cell line characteristics + factors and human/cell-lines template fields | [#13347](https://github.com/bigbio/sdrf-annotated-datasets/pull/13347) |
| PXD017103 | FALSE POSITIVE: replicate 2 labelled once and measured in both TMT sets (bridging); published techrep 2 is correct. Left as published | released on #8722 |
| PXD017417 | Real defect: techrep restarted 1–4 per dissociation method within one evaluation sample → 1..n | [#13298](https://github.com/bigbio/sdrf-annotated-datasets/pull/13298) |
| PXD018116 | Real defect: one reference source in 3 TMT sets distinguished by techrep; each set had its own aliquot of an unlabelled pool → one source per set | [#13297](https://github.com/bigbio/sdrf-annotated-datasets/pull/13297) |
| PXD020411 | Real defect: digested and non-digested portions of 4 venom samples shared source names → separate sources | [#13295](https://github.com/bigbio/sdrf-annotated-datasets/pull/13295) |
