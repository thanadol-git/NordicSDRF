# nordic5_20261229_2018 — status

Inspect batch (published `datasets/` SDRFs flagged `duplicate_row_coordinate` / `techrep_varies_within_file`). All five claimed on #8722.

| PXD | Outcome | BigBio |
|-----|---------|--------|
| PXD021218 | Real defect: one `Reference` source on TMT126 in 5 sets, set number used as techrep. Each set had its own labelled aliquot (Ref1–Ref5 in the deposited design PDF) → one source per set, techrep 1 | [#13341](https://github.com/bigbio/sdrf-annotated-datasets/pull/13341) |
| PXD025344 | Real defect: unfractionated LWAC run of the male mix shared coordinates with high-pH fraction 1 → technical replicate 2 (same pooled mix measured again) | [#13344](https://github.com/bigbio/sdrf-annotated-datasets/pull/13344) |
| PXD025858 | Real defect: total-proteome and phospho runs shared coordinates → separate phospho sources + enrichment process characteristic/factor; fractionation method added | [#13346](https://github.com/bigbio/sdrf-annotated-datasets/pull/13346) |
| PXD026370 | Real defect: 11 repeated subject runs all techrep 1 → 1..n per subject (MaxQuant suffix order); QC numbering made contiguous (no QC4 exists) | [#13345](https://github.com/bigbio/sdrf-annotated-datasets/pull/13345) |
| PXD032049 | Real defect: round-2 TMT re-measurements of round-1 samples had techrep 1 → technical replicate 2 on all 8 re-measured channels (bridging encoding) | [#13343](https://github.com/bigbio/sdrf-annotated-datasets/pull/13343) |
