# nordic5_20261230_2044 — status

`clinical_columns_without_template` batch 9 (merged pilot pattern: add `comment[sdrf template]` = `NT=clinical-metadata;VV=v1.0.0`, no values changed). All five claimed on #8722.

| PXD | Columns needing the template | BigBio |
|-----|------------------------------|--------|
| PXD033550 | dose, exposure duration | [#13588](https://github.com/bigbio/sdrf-annotated-datasets/pull/13588) |
| PXD036188 | compound; also added the template's required `characteristics[disease]` = `not applicable` (missing in the published file) | [#13589](https://github.com/bigbio/sdrf-annotated-datasets/pull/13589) |
| PXD037090 | genetic modification | [#13489](https://github.com/bigbio/sdrf-annotated-datasets/pull/13489) |
| PXD037681 | compound (factor) | [#13587](https://github.com/bigbio/sdrf-annotated-datasets/pull/13587) |
| PXD038312 | compound, dose | [#13492](https://github.com/bigbio/sdrf-annotated-datasets/pull/13492) |

Notes: older local `BLOCKED.md` files remain for PXD037681 (TMT channel map not backed by a deposited table; also in #13587) and PXD038312.
