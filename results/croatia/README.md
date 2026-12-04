# Croatia: 10 smallest unannotated PXDs by deposited RAW bytes

Selected on 2026-12-04 from PRIDE projects with a Croatia affiliation. The selection, byte counts and deposit titles are in `smallest10_batch.tsv`; `selection_summary.json` records the search filters. Deposited PRIDE project/file metadata and workbooks were inspected under the local ignored `scratchpad/<PXD>/` cache. The selector and workbook extractor are in `scripts/batches/`.

## Review outcome

| PXD | Outcome | Evidence limit |
| --- | --- | --- |
| [PXD034963](https://www.ebi.ac.uk/pride/archive/projects/PXD034963) | **Independent PASS**, 18 SDRF rows in `sandbox/PXD034963/` | Deposited sample workbook explicitly links every TMT channel to each of three RAW files. |
| [PXD024083](https://www.ebi.ac.uk/pride/archive/projects/PXD024083) | Unapproved 17-row candidate, retained in sandbox | The channel sheet has two rows but does not state which is `ten1.raw` or `ten2.raw`. Organism part was corrected to *longissimus lumborum* after the failed review; the RAW link remains unknown. |
| [PXD030446](https://www.ebi.ac.uk/pride/archive/projects/PXD030446) | Blocked; channel sheet transcribed | The two TMT rows are not linked to `ten1.raw`/`ten2.raw`; the protocol does not identify a digestion enzyme. |
| [PXD025241](https://www.ebi.ac.uk/pride/archive/projects/PXD025241) | Unapproved 16-row candidate, retained in sandbox | Deposited sheet assigns seven controls and six disease samples, whereas the PRIDE project/paper Methods report six controls and seven disease samples. DDA is also inferred. |
| [PXD018692](https://www.ebi.ac.uk/pride/archive/projects/PXD018692) | Unapproved 15-row candidate, retained in sandbox | Pooled internal standard composition/sex and acquisition/digestion details lack direct evidence. |
| [PXD064756](https://www.ebi.ac.uk/pride/archive/projects/PXD064756) | Blocked | Six RAW files are present, but none is linked to control versus integrin αV knockdown or to the described triplicates. |
| [PXD015958](https://www.ebi.ac.uk/pride/archive/projects/PXD015958) | Unapproved 34-row candidate, retained in sandbox | Cow IDs, days and TMT channels are deposited, but the workbook's F2–F5 run codes are not linked to RAW `tenplex1`–`tenplex4`. |
| [PXD014358](https://www.ebi.ac.uk/pride/archive/projects/PXD014358) | Blocked | The 13 RAW names suggest repeated/timestamped suspension injections, but no deposited key establishes their sample/fraction/reinjection relationships. |
| [PXD018827](https://www.ebi.ac.uk/pride/archive/projects/PXD018827) | Blocked; channel sheet transcribed | TMT reporter treatment groups are deposited for all four multiplexes; individual mouse identities and replicate relationships are absent. |
| [PXD049261](https://www.ebi.ac.uk/pride/archive/projects/PXD049261) | Blocked; channel sheet transcribed | TMT reporter treatment groups are deposited for all four multiplexes; individual mouse identities and replicate relationships are absent. |

Each unapproved candidate is named `*.unapproved.tsv`, with source tables, evidence manifest and independent review JSON in its sandbox directory. It must not be treated as an approved SDRF. The three blocked TMT studies have literal `channel_map.tsv` files, with no inferred sample identity or RAW pairing.

The approved PXD034963 SDRF was validated with `parse_sdrf validate-sdrf -t ms-proteomics -t vertebrates` and independently approved at SHA-256 `49f54c155554d0990f4fc7d6e4834d4f0a86539f678429b173fef3aaf5e7dd1d`. Its reviewer report is `sandbox/PXD034963/independent_review.json`.
