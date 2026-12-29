# nordic5_20261229_1514 — status

Accessions: `batches/nordic5_20261229_1514/accessions.txt`  
Branch: `nordic5_20261229_1514` (worktree `.claude/worktrees/nordic5_20261229_1514`)  
Re-audit: `python3 scripts/run_nordic_batch.py nordic5_20261229_1514`

## Status

Step 4: judgement-call inspect findings on published BigBio files (corrected audit rules). Claimed on #8722. Update PRs start from the published file and lead with a defect audit.

| PXD | Outcome | Update PR | Notes |
|-----|---------|-----------|-------|
| PXD003710 | UPDATE, PASS | [#13173](https://github.com/bigbio/sdrf-annotated-datasets/pull/13173) | techrep counter for two TMT131 references → one reference source per plex, techrep 1, plex as prep batch |
| PXD025882 | UPDATE, PASS | [#13177](https://github.com/bigbio/sdrf-annotated-datasets/pull/13177) | biological replicate per horse (DIA H1–H3, library A–I); adds evidence + provenance |
| PXD004163 | UPDATE, PASS | [#13179](https://github.com/bigbio/sdrf-annotated-datasets/pull/13179) | strip-2 fractions +72; 110 missing runs added (34 → 144); TMT126…131 labels; TMT6plex mods |
| PXD000282 | LEAVE AS PUBLISHED | — | false positive: crude/depleted plasma summed per mouse, never compared; released |
| PXD006291 | UPDATE, PASS (round 2) | [#13180](https://github.com/bigbio/sdrf-annotated-datasets/pull/13180) | techrep counter removed; fractions 72·k + well within each plex only; set-2 tissue sources from the PRIDE per-channel description; pool per set; TMT126…131 labels; convert-openms now gives four separate plexes |

## Audit

_Refreshed 2026-12-29 14:14 UTC_

| PXD | action | severity | findings |
|-----|--------|----------|----------|
| PXD004163 | `inspect` | major | minor:uppercase_column_name; major:duplicate_row_coordinate; minor:fractionation_unspecified; minor:factor_without_matching_column |
| PXD006291 | `inspect` | major | minor:uppercase_column_name; major:techrep_varies_within_file; minor:fractionation_unspecified; minor:factor_without_matching_column |
| PXD003710 | `inspect` | major | major:techrep_varies_within_file; minor:multiplex_without_prep_batch |
| PXD000282 | `inspect` | major | major:characteristic_varies_without_factor; info:biolrep_all_ones |
| PXD025882 | `inspect` | major | info:biolrep_all_ones; major:biolrep_collapsed_within_factor |
