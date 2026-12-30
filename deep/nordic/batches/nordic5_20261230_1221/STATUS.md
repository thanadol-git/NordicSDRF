# nordic5_20261230_1221 — status

First full batch of `clinical_columns_without_template` fixes, following the merged pilot (#13081, #13083, #13084, #13086, #13087): add `comment[sdrf template]` = `NT=clinical-metadata;VV=v1.0.0`, no values changed. All five claimed on #8722.

| PXD | Columns needing the template | Outcome | BigBio |
|-----|------------------------------|---------|--------|
| PXD000554 | compound, dose, exposure duration | template declared | [#13396](https://github.com/bigbio/sdrf-annotated-datasets/pull/13396) |
| PXD002168 | compound, dose | template declared | [#13394](https://github.com/bigbio/sdrf-annotated-datasets/pull/13394) |
| PXD002172 | compound, dose, exposure duration | FALSE POSITIVE: file already declares oncology-metadata, which extends clinical-metadata. Left as published | released on #8722 |
| PXD003549 | dose, exposure duration | template declared | [#13395](https://github.com/bigbio/sdrf-annotated-datasets/pull/13395) |
| PXD004311 | compound, dose | template declared | [#13397](https://github.com/bigbio/sdrf-annotated-datasets/pull/13397) |

Audit-rule note: `clinical_columns_without_template` should follow template `extends` (oncology-metadata → clinical-metadata). 13 of 132 candidate files already declare oncology-metadata.
