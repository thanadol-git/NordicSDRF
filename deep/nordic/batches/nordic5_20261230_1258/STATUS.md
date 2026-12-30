# nordic5_20261230_1258 — status

`clinical_columns_without_template` batch 3 (merged pilot pattern: add `comment[sdrf template]` = `NT=clinical-metadata;VV=v1.0.0`, no values changed). All five claimed on #8722.

| PXD | Columns needing the template | BigBio |
|-----|------------------------------|--------|
| PXD009955 | genetic modification | [#13413](https://github.com/bigbio/sdrf-annotated-datasets/pull/13413) |
| PXD010612 | genetic modification | [#13410](https://github.com/bigbio/sdrf-annotated-datasets/pull/13410) |
| PXD010999 | genetic modification | [#13412](https://github.com/bigbio/sdrf-annotated-datasets/pull/13412) |
| PXD011314 | dose | [#13408](https://github.com/bigbio/sdrf-annotated-datasets/pull/13408) |
| PXD011767 | genetic modification (factor) | [#13407](https://github.com/bigbio/sdrf-annotated-datasets/pull/13407) |

Notes: PXD011767 has an older local `annotations/PXD011767.BLOCKED.md` questioning the dimethyl channel-to-condition mapping (unchanged, also noted in #13407). PXD009955 keeps pre-existing live-OLS errors on `characteristics[sample type]` and wrong reagent accessions (noted in its PR).
