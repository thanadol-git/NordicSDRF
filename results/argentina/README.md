# Argentina smallest-15 batch

Selected 2026-12-03 on `codex/argentina-15` from the 68 previously confirmed Argentina-affiliated PRIDE projects in `buenos_aires_candidates.tsv`. A current PRIDE keyword search for Argentina returned those 68 plus five false positives whose project countries are Uruguay (two), United States, Germany, and New Zealand. Projects already in the annotated corpus or local `annotations/` were excluded. The 18 remaining projects with deposited RAW files were ranked by the sum of PRIDE `fileSizeBytes` for files in category `RAW`; the smallest 15 are recorded in `smallest15_batch.tsv`.

`evidence_triage.tsv` records progress and the sample mapping needed for each selected project. Five SDRFs, PXD045048, PXD040936, PXD010607, PXD013550, and PXD025730, have been built from evidence tables, pass `parse_sdrf` validation, and have independent PASS reviews with hash-bound review receipts. PXD047761 and PXD026829 are retained in `sandbox/` after independent review found unresolved method evidence. Eight accessions remain in evidence triage because their coded RAW filenames lack a verified sample or condition key.

Selection is reproducible with `python scripts/batches/select_argentina_15.py --refresh`. The script uses public PRIDE project/file metadata and local corpus exclusions; `--refresh` may change the ranked batch when PRIDE or corpus contents change.
