# nordic5_20261231_1057 — status

`clinical_columns_without_template` batch. All five claimed on #8722 (PXD058691 and PXD060721 skipped: claimed by ypriverol).

| PXD | Columns / fix | BigBio |
|-----|---------------|--------|
| PXD058567 | genetic modification; declared clinical-metadata | [#13615](https://github.com/bigbio/sdrf-annotated-datasets/pull/13615) |
| PXD060125 | round 1 FAILED (in-vitro HDX-MS of purified proteins, so clinical-metadata is wrong); round 2 renamed `compound` to `protein` (CHEBI:36080) in the characteristics and factor headers, no values changed, no template added | [#13617](https://github.com/bigbio/sdrf-annotated-datasets/pull/13617) |
| PXD060348 | compound; declared clinical-metadata | [#13612](https://github.com/bigbio/sdrf-annotated-datasets/pull/13612) |
| PXD061105 | `factor value[compound]` only; declared clinical-metadata | [#13614](https://github.com/bigbio/sdrf-annotated-datasets/pull/13614) |
| PXD061498 | compound, dose; declared clinical-metadata | [#13616](https://github.com/bigbio/sdrf-annotated-datasets/pull/13616) |

Follow-ups (value updates, out of scope): PXD061105 add characteristics[compound]/[dose]; PXD061498 DMSO/rapamycin to ChEBI labels and `Deamidation` to `Deamidated`; PXD058567 / PXD060348 free-text values. Stale local `annotations/PXD061498.BLOCKED.md` contradicts the published SDRF (RAW headers confirm Exploris 480).
