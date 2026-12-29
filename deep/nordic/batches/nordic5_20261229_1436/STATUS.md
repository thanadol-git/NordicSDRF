# nordic5_20261229_1436 — status

Accessions: `batches/nordic5_20261229_1436/accessions.txt`  
Branch: `nordic5_20261229_1436` (worktree `.claude/worktrees/nordic5_20261229_1436`)  
Re-audit: `python3 scripts/run_nordic_batch.py nordic5_20261229_1436`

## Status

Pilot of update PRs to published BigBio files, after the audit fix in sdrf-skills `fix/audit-mechanical-severity` (86358f2: DIA NT/AC label → info; fractionation method and factor mirroring → minor). Remaining spec-backed mechanical class: clinical-only columns (TERMS.tsv) without the clinical-metadata template. Fix = declare `NT=clinical-metadata;VV=v1.0.0`; no value changes. Claimed on #8722 with PXD057901 (PRM sibling).

| PXD / SDRF | Gate | Rounds | Rows | Notes |
|-----|------|--------|------|-------|
| PXD027331 | CONTRIBUTED | 1 | 32 | ours (merged #11759); phenotype; independent PASS; update PR [#13081](https://github.com/bigbio/sdrf-annotated-datasets/pull/13081) |
| PXD001479 | CONTRIBUTED | 1 | 24 | maintainer import; phenotype; independent PASS; update PR [#13083](https://github.com/bigbio/sdrf-annotated-datasets/pull/13083) |
| PXD003165 | CONTRIBUTED | 1 | — | maintainer import; compound; independent PASS; update PR [#13084](https://github.com/bigbio/sdrf-annotated-datasets/pull/13084) |
| PXD005454 | CONTRIBUTED | 1 | 288 | maintainer import; dose; independent PASS; update PR [#13086](https://github.com/bigbio/sdrf-annotated-datasets/pull/13086) |
| PXD008648 | CONTRIBUTED | 1 | — | maintainer import; genetic modification; independent PASS; update PR [#13087](https://github.com/bigbio/sdrf-annotated-datasets/pull/13087) |
| PXD057901-prm | CONTRIBUTED | 4 | 36 | Denmark; round-4 PASS (nordic5-20261229-r4) after fixes for labels/sample type, ambiguous E3 runs (4 blocked: PXD057901-prm-e3.BLOCKED.md) and collision energy 30 NCE; [#13131](https://github.com/bigbio/sdrf-annotated-datasets/pull/13131) `datasets/` |

## Audit

_Refreshed 2026-12-29 13:36 UTC_

| PXD | action | severity | findings |
|-----|--------|----------|----------|
| PXD027331 | `inspect` | major | major:clinical_columns_without_template |
| PXD001479 | `inspect` | major | major:clinical_columns_without_template |
| PXD003165 | `inspect` | major | major:fractionation_unspecified; major:clinical_columns_without_template |
| PXD005454 | `inspect` | major | minor:multiplex_without_prep_batch; major:clinical_columns_without_template |
| PXD008648 | `inspect` | major | minor:generic_source_names; major:clinical_columns_without_template |
| PXD057901 | `keep` | info | — |

## Sandbox cleanup after promotion (2026-12-29)

Precedent: maintainer PR #10652 ("Remove sandbox/PXD065565, now published in datasets/"). Deletions scoped to `sandbox/<PXD>/` only; `datasets/` untouched.

| PXD | Promoted in | Cleanup PR | Change |
|-----|-------------|------------|--------|
| PXD036832 | #12552 | [#13067](https://github.com/bigbio/sdrf-annotated-datasets/pull/13067) | remove sandbox folder (4 files) |
| PXD020812 | #12549 | [#13069](https://github.com/bigbio/sdrf-annotated-datasets/pull/13069) | remove sandbox folder (3 files) |
| PXD045452 | #12550 | [#13070](https://github.com/bigbio/sdrf-annotated-datasets/pull/13070) | remove sandbox folder (5 files) |
| PXD063928 | #12551 | [#13071](https://github.com/bigbio/sdrf-annotated-datasets/pull/13071) | remove sandbox folder (4 files) |
| PXD060347 | #12748 | [#13072](https://github.com/bigbio/sdrf-annotated-datasets/pull/13072) | remove sandbox folder (4 files) |
| PXD070680 | #12657 | [#13073](https://github.com/bigbio/sdrf-annotated-datasets/pull/13073) | remove sandbox folder (4 files) |
| PXD020548 | #12659 | [#13074](https://github.com/bigbio/sdrf-annotated-datasets/pull/13074) | delete latestage/library copies; BLOCKED.md now discovery-only |

Not touched: `sandbox/PXD069055` (another annotator's entry; still covers the 18 blocked NP ECM runs).
