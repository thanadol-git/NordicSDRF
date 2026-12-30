# nordic5_20261230_1415 — status

`clinical_columns_without_template` batch 5 (merged pilot pattern: add `comment[sdrf template]` = `NT=clinical-metadata;VV=v1.0.0`, no values changed). All five claimed on #8722.

| PXD | Columns needing the template | BigBio |
|-----|------------------------------|--------|
| PXD013346 | genetic modification — rebuilt on the new upstream SDRF after BigBio's acquisition-metadata bulk update (89cacb8b14); round-2 review | [#13465](https://github.com/bigbio/sdrf-annotated-datasets/pull/13465) |
| PXD017031 | genetic modification, genotype | [#13463](https://github.com/bigbio/sdrf-annotated-datasets/pull/13463) |
| PXD017201 | compound, phenotype | [#13461](https://github.com/bigbio/sdrf-annotated-datasets/pull/13461) |
| PXD017946 | genetic modification (factor) | [#13460](https://github.com/bigbio/sdrf-annotated-datasets/pull/13460) |
| PXD019267 | dose (factor) | [#13462](https://github.com/bigbio/sdrf-annotated-datasets/pull/13462) |

Notes: older local `BLOCKED.md` files remain next to published SDRFs for PXD017946 (TMT11 channel map; also noted in #13460) and PXD019267.
