# nordic5_20261230_2009 — status

`clinical_columns_without_template` batch 6 (merged pilot pattern: add `comment[sdrf template]` = `NT=clinical-metadata;VV=v1.0.0`, no values changed). All five claimed on #8722.

| PXD | Columns needing the template | BigBio |
|-----|------------------------------|--------|
| PXD020326 | genetic modification | [#13468](https://github.com/bigbio/sdrf-annotated-datasets/pull/13468) |
| PXD020383 | phenotype | [#13470](https://github.com/bigbio/sdrf-annotated-datasets/pull/13470) |
| PXD021494 | compound (factor) | [#13471](https://github.com/bigbio/sdrf-annotated-datasets/pull/13471) |
| PXD021947 | compound | [#13467](https://github.com/bigbio/sdrf-annotated-datasets/pull/13467) |
| PXD023865 | genetic modification | [#13469](https://github.com/bigbio/sdrf-annotated-datasets/pull/13469) |

Follow-ups (value-changing, separate PRs): PXD020383 encodes 6 gel fractions per lysate as separate sources, lineages not recorded, 2 of 90 RAW files unannotated. PXD023865 TMT11 channel/fraction map not backed by a deposited table (older local BLOCKED.md agrees).
