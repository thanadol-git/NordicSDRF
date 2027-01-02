# nordic5_20261231_1011a — status

`clinical_columns_without_template` batch, plus one full re-annotation. All five claimed on #8722.

| PXD | Fix | BigBio |
|-----|-----|--------|
| PXD038367 | declared clinical-metadata | [#13597](https://github.com/bigbio/sdrf-annotated-datasets/pull/13597) |
| PXD038477 | declared clinical-metadata | [#13592](https://github.com/bigbio/sdrf-annotated-datasets/pull/13592) |
| PXD040461 | declared clinical-metadata; added required `characteristics[disease]` = `not applicable` | [#13600](https://github.com/bigbio/sdrf-annotated-datasets/pull/13600) |
| PXD043637 | declared clinical-metadata | [#13599](https://github.com/bigbio/sdrf-annotated-datasets/pull/13599) |
| PXD041268 | full re-annotation: the published sample columns described a plant study. Now 348 RAW x 16 TMTpro channels (5568 rows), 242 tumour / 192 paired healthy / 1 excluded healthy / 29 pooled 134N references; stage from Suppl. Data 3; Lumos and Eclipse from RAW headers. The channel map was re-derived independently by the reviewer from the PD exports (434/434 identical). | [#13789](https://github.com/bigbio/sdrf-annotated-datasets/pull/13789) |

Notes: PXD041268 Eclipse MS settings are assumed from the paper's Lumos method; the disease label is a MONDO synonym (minor).
