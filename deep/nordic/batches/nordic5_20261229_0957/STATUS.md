# nordic5_20261229_0957 — status

Accessions: `batches/nordic5_20261229_0957/accessions.txt`  
Branch: `nordic5_20261229_0957` (worktree `.claude/worktrees/nordic5_20261229_0957`)  
Re-audit: `python3 scripts/run_nordic_batch.py nordic5_20261229_0957`

## Status

Source: 2026-12-29 full audit `fix` queue, minus PXD020157 and PXD016005 (claimed by another annotator) and PXD052232 (their sandbox entry). Claimed on #8722. One worker per PXD.

| PXD / SDRF | Gate | Rounds | Rows | Notes |
|-----|------|--------|------|-------|
| PXD003700 | BLOCKED | — | — | Denmark; only change since PASS was the ms-proteomics v2.0.0 bump, but all 4 siblings already FAILED a fresh review at their current digests (Trypsin unsourced; inferred heavy channel / replicates / search mods); paper closed, supplements behind Cloudflare; RELEASED on #8722 |
| PXD020548-latestage | CONTRIBUTED | — | 84 | Sweden; organism part per specimen type (Suppl. Table 10); PRIDE TMT flag recorded as resolved conflict (BigBio CI does not run rules --record); independent PASS (nordic5-20261229-r1); [#12659](https://github.com/bigbio/sdrf-annotated-datasets/pull/12659) `datasets/` |
| PXD020548-library | CONTRIBUTED | — | 80 | Sweden; fractionation restored (HiRIEF / hpHRP); pooled reference, no factor by design; independent PASS (nordic5-20261229-r1); [#12659](https://github.com/bigbio/sdrf-annotated-datasets/pull/12659) `datasets/` |
| PXD020548-discovery | BLOCKED | — | 144 | Sweden; no well-to-patient map; a data-driven candidate map contradicts sex (EIF1AY) and histology markers, so not used |
| PXD047707 | BLOCKED | — | — | Sweden; no TMTpro channel map (pdResult has no factors; samples named only by channel; supplement tables per-protein only); sandbox 12-channel map is a regression fit, not used; fractionation method (hpHRP) found and recorded in the blocker note; RELEASED on #8722 |
| PXD060347 | CONTRIBUTED | 2 | 510 | Sweden; six siblings (dia-proteome/phospho after one repair round: sex from the submitters' SDRF_FILE.txt; four DDA siblings PASS first round); [#12748](https://github.com/bigbio/sdrf-annotated-datasets/pull/12748) `datasets/` |
| PXD070680 | CONTRIBUTED | — | 163 | Denmark; proteome diaPASEF re-verified against authors' Rename.xlsx (Zenodo); DIA bare label, CID, biological replicate = participant; 244 runs stay blocked (sample sheets never deposited); independent PASS (nordic5-20261229-r1); [#12657](https://github.com/bigbio/sdrf-annotated-datasets/pull/12657) `datasets/` |

## Audit

_Refreshed 2026-12-29 10:24 UTC_

| PXD | action | severity | findings |
|-----|--------|----------|----------|
| PXD003700 | `fix` | major | major:review_stale; major:review_stale; major:review_stale; major:review_stale |
| PXD020548 | `fix` | major | minor:no_factors; minor:no_factors; major:review_missing; info:review_approved |
| PXD047707 | `fix` | major | major:fractionation_unspecified; minor:multiplex_without_prep_batch |
| PXD060347 | `fix` | major | info:biolrep_all_ones; info:biolrep_all_ones; minor:no_factors; major:review_missing |
| PXD070680 | `promote` | info | info:review_approved |
