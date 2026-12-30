# nordic5_20261230_0750 — status

Inspect batch (published `datasets/` SDRFs flagged `duplicate_row_coordinate` / `techrep_varies_within_file`). All five claimed on #8722.

| PXD | Outcome | BigBio |
|-----|---------|--------|
| PXD057192 | Real defect: Lys-C/trypsin MED-FASP → fractions 1/2; 4 missing RAW rows added; age group and disease characteristics + factors from the submitter key; sample 50 encoded as blank; searched modifications | [#13383](https://github.com/bigbio/sdrf-annotated-datasets/pull/13383) |
| PXD057988 | FALSE POSITIVE: trypsin/Glu-C runs and gel bands of one sample, distinguished by comment columns. Left as published (oxidation targets M,H,W,Y incomplete — possible follow-up) | released on #8722 |
| PXD063020 | Real defect: Lys-C/trypsin MED-FASP → fractions 1/2; searched modifications; culture characteristics | [#13357](https://github.com/bigbio/sdrf-annotated-datasets/pull/13357) |
| PXD065508 | Real defect: one reference source in 3 TMT sets distinguished by techrep; Ref 1/2/3 per set → one source per set | [#13358](https://github.com/bigbio/sdrf-annotated-datasets/pull/13358) |
| PXD066812 | Real defect: submitter aliquot index copied into techrep inside every RAW → techrep 1; per-plex pools `pooled`; TMTpro modifications | [#13384](https://github.com/bigbio/sdrf-annotated-datasets/pull/13384) |
