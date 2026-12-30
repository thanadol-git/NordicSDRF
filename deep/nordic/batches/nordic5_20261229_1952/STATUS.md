# nordic5_20261229_1952 — status

Inspect batch (published `datasets/` SDRFs flagged `duplicate_row_coordinate` / `techrep_varies_within_file`). All five claimed on #8722.

| PXD | Outcome | BigBio |
|-----|---------|--------|
| PXD001963 | Real defect: super-SILAC heavy standard had technical replicate 1–24 in file order. One `pooled` standard source per patient mix; round 2 after review asked for `pooled` | [#13291](https://github.com/bigbio/sdrf-annotated-datasets/pull/13291) |
| PXD005300 | Real defect: both runs of every sample technical replicate 1; 4 source names shifted by one row (inherited from PRIDE/BioSamples); biological replicate numbered per paper | [#13286](https://github.com/bigbio/sdrf-annotated-datasets/pull/13286) |
| PXD012676 | Real defect: two TMT plexes shared one reference source (techrep 2 on plex G). Per-plex references REFR/REFG from the deposited protein table | [#13285](https://github.com/bigbio/sdrf-annotated-datasets/pull/13285) |
| PXD013142 | Real defect: Lys-C/trypsin MED-FASP digests duplicated coordinates → fractions 1/2; instrument Q Exactive HF; 2 missing modifications | [#13289](https://github.com/bigbio/sdrf-annotated-datasets/pull/13289) |
| PXD020586 | Real defect: per-batch carrier/reference reused across 24 plexes; MS3 library channel replicate used as techrep | [#13288](https://github.com/bigbio/sdrf-annotated-datasets/pull/13288) |
