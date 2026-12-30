# nordic5_20261230_0709 — status

Inspect batch (published `datasets/` SDRFs flagged `duplicate_row_coordinate` / `techrep_varies_within_file`). All five claimed on #8722.

| PXD | Outcome | BigBio |
|-----|---------|--------|
| PXD034623 | Real defect: run digit read as donor, one source covering 3 donors. Per-set individuals (IDO2/3/4, submitter names; round 2 after review rejected inferred donor numbers); IDO2_23–26 PBS 12 h per the Spectronaut report; no phospho enrichment on DIA runs | [#13355](https://github.com/bigbio/sdrf-annotated-datasets/pull/13355) |
| PXD041654 | Real defect: each donor's two culture conditions shared one source → per donor × condition, characteristics[individual]; instrument Synapt G2-Si HDMS | [#13354](https://github.com/bigbio/sdrf-annotated-datasets/pull/13354) |
| PXD042671 | Real defect: one reference-pool source in 8 TMT sets distinguished by techrep; REF 1–8 per set in deposited sheets → one source per set | [#13350](https://github.com/bigbio/sdrf-annotated-datasets/pull/13350) |
| PXD043071 | FALSE POSITIVE: proteome and phospho runs of each mouse share a source, distinguished by `comment[enrichment]` (BigBio CI exempts this). Left as published | released on #8722 |
| PXD047102 | Real defect: Lys-C/trypsin MED-FASP digests → fractions 1/2; searched modifications added | [#13349](https://github.com/bigbio/sdrf-annotated-datasets/pull/13349) |
