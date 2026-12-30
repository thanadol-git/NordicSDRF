# nordic5_20261229_1955 — status

Inspect batch (published `datasets/` SDRFs flagged `duplicate_row_coordinate` / `techrep_varies_within_file`). All five claimed on #8722.

| PXD | Outcome | BigBio |
|-----|---------|--------|
| PXD003138 | Real defect: super-SILAC heavy standard had technical replicate 1–159 as a counter. One `pooled` standard source per sample mix; round 2 after review asked for `pooled` | [#13292](https://github.com/bigbio/sdrf-annotated-datasets/pull/13292) |
| PXD006458 | Real defect: same pattern as PXD003138 (207 RAW, shared raw files); `pooled` applied before review | [#13290](https://github.com/bigbio/sdrf-annotated-datasets/pull/13290) |
| PXD012015 | Real defect: one sample injected six times under different methods, all techrep 1 → 1..6 | [#13287](https://github.com/bigbio/sdrf-annotated-datasets/pull/13287) |
| PXD014131 | Real defect: Lys-C/trypsin digests → fractions 1/2; 10 trypsin hepatocyte runs on the wrong donor (shifted Sample_ID in the deposited design; fixed via MaxQuant Experiment numbers); Q Exactive HF; 2 missing modifications (round 2) | [#13342](https://github.com/bigbio/sdrf-annotated-datasets/pull/13342) |
| PXD015089 | FALSE POSITIVE: replicate 2 is one labelled sample measured in both TMT sets; published technical replicate 2 is correct. Round-1 split rejected by review (would inflate replicates). Left as published | released on #8722 |

Audit-rule note: `techrep_varies_within_file` should not fire for a sample measured in more than one plex (bridging pattern).
