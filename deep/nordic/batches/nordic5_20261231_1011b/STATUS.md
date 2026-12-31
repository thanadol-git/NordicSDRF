# nordic5_20261231_1011b — status

`clinical_columns_without_template` batch (merged pilot pattern: add `comment[sdrf template]` = `NT=clinical-metadata;VV=v1.0.0`, no values changed). All five claimed on #8722.

| PXD | Columns needing the template | BigBio |
|-----|------------------------------|--------|
| PXD045258 | genetic modification | [#13596](https://github.com/bigbio/sdrf-annotated-datasets/pull/13596) |
| PXD045597 | genetic modification | [#13601](https://github.com/bigbio/sdrf-annotated-datasets/pull/13601) |
| PXD046843 | compound | [#13594](https://github.com/bigbio/sdrf-annotated-datasets/pull/13594) |
| PXD047394 | compound, dose | [#13598](https://github.com/bigbio/sdrf-annotated-datasets/pull/13598) |
| PXD049123 | round 1 FAILED (all six clinical columns empty on every row); round 2 removed the empty columns instead, no template declared | [#13603](https://github.com/bigbio/sdrf-annotated-datasets/pull/13603) |

Notes: declaring the template turns on its EFO/ChEBI checks, so free-text `genetic modification` / `compound` values now give warnings (exit 0; values unchanged). PXD049123 compound/dose could be filled from the paper in a separate update.
