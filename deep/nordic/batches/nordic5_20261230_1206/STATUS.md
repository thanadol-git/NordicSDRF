# nordic5_20261230_1206 — status

Inspect batch: the last published SDRFs flagged `techrep_varies_within_file` (PXD068580 skipped: claimed by another annotator on #8722). All three claimed on #8722.

| PXD | Outcome | BigBio |
|-----|---------|--------|
| PXD003822 | Real defect in the 4 super-SILAC siblings: one shared heavy standard source with techrep counter → one standard source per spiked sample, techrep = light value; the 2 label-free siblings unchanged | [#13389](https://github.com/bigbio/sdrf-annotated-datasets/pull/13389) |
| PXD073925 | Real defect: deuterated TMTpro channels (same samples, same 32plex injection) had techrep 2 → 1; laterality characteristic | [#13392](https://github.com/bigbio/sdrf-annotated-datasets/pull/13392) |
| PXD074049 | Same defect as its phospho sibling PXD073925 (global proteome) | [#13393](https://github.com/bigbio/sdrf-annotated-datasets/pull/13393) |
