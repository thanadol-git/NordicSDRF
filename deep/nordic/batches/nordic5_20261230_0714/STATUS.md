# nordic5_20261230_0714 — status

Inspect batch (published `datasets/` SDRFs flagged `duplicate_row_coordinate` / `techrep_varies_within_file`). All five claimed on #8722.

| PXD | Outcome | BigBio |
|-----|---------|--------|
| PXD047218 | Real defect: all 24 diaPASEF runs pointed at `AllRawFiles.zip` → one `.d` data file per run, zip in comment[file uri] | [#13353](https://github.com/bigbio/sdrf-annotated-datasets/pull/13353) |
| PXD050441 | Techrep flag FALSE POSITIVE (reference rats R30/R18 re-measured in set 2, left as published); separate real defect fixed: set-2 rats reused biological replicate 1–4 → 5–8 per group | [#13351](https://github.com/bigbio/sdrf-annotated-datasets/pull/13351) |
| PXD054989 | Real defect: per-channel techrep 1–3 / 4–6 inside multiplexed RAWs → MS2 = 1, MS3 = 2 | [#13352](https://github.com/bigbio/sdrf-annotated-datasets/pull/13352) |
| PXD056756 | Real defect: HDX source per state reused across labeling times → one source per state × time; replicate gaps closed | [#13348](https://github.com/bigbio/sdrf-annotated-datasets/pull/13348) |
| PXD056929 | Real defect: DDA and DIA, unfractionated and SEC runs in one file → split into four siblings (round 2 added European ancestry) | [#13382](https://github.com/bigbio/sdrf-annotated-datasets/pull/13382) |
