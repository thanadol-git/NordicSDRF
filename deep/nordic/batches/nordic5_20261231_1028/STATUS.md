# nordic5_20261231_1028 — status

`clinical_columns_without_template` batch (merged pilot pattern: add `comment[sdrf template]` = `NT=clinical-metadata;VV=v1.0.0`, no values changed). All five claimed on #8722.

| PXD | Columns needing the template | BigBio |
|-----|------------------------------|--------|
| PXD053388 | dose (8 levels, 2D-TPP) | [#13607](https://github.com/bigbio/sdrf-annotated-datasets/pull/13607) |
| PXD056564 | exposure duration, genotype | [#13605](https://github.com/bigbio/sdrf-annotated-datasets/pull/13605) |
| PXD057148 | genetic modification | [#13608](https://github.com/bigbio/sdrf-annotated-datasets/pull/13608) |
| PXD057925 | dose | [#13610](https://github.com/bigbio/sdrf-annotated-datasets/pull/13610) |
| PXD058045 | compound | [#13609](https://github.com/bigbio/sdrf-annotated-datasets/pull/13609) |

Follow-ups (value updates, out of scope here): PXD057925 six channels recorded as 100 uM while PRIDE mentions only 30 uM; PXD058045 compounds NMSP830 / AS18422856 not in PRIDE; PXD056564 replicate structure (biological replicate 1 everywhere); PXD057148 free-text genetic modification value.
