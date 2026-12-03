# Argentina smallest-15 batch

Selected 2026-12-03 on `codex/argentina-15` from the 68 previously confirmed Argentina-affiliated PRIDE projects in `buenos_aires_candidates.tsv`. A current PRIDE keyword search for Argentina returned those 68 plus five false positives whose project countries are Uruguay (two), United States, Germany, and New Zealand. Projects already in the annotated corpus or local `annotations/` were excluded. The 18 remaining projects with deposited RAW files were ranked by the sum of PRIDE `fileSizeBytes` for files in category `RAW`; the smallest 15 are recorded in `smallest15_batch.tsv`.

`evidence_triage.tsv` records progress and the sample mapping needed for each selected project. Eight SDRFs, PXD045048, PXD040936, PXD010607, PXD013550, PXD025730, PXD026829, PXD017347, and a scoped six-run PXD047761 annotation, have been built from evidence tables, pass `parse_sdrf` validation, and have independent PASS reviews with hash-bound review receipts. The remaining three PXD047761 KD runs, PXD018988, and PXD024698 are retained in `sandbox/` after independent review found unresolved evidence. The PXD018988 draft covers six RAW files and passes parser validation, but the DDA claim is unsupported and the JV01/JV02 phosphate mapping is absent. Five accessions have accession-checked evidence dossiers but await a verified sample or condition key; none has been promoted to an SDRF. Public PRIDE Globus HTTPS access on 2026-12-03 allowed retrieval of PXD017347 `metadata.csv` and merged-results summary, four PXD056191 search CSVs, and Proteome Discoverer result metadata for PXD024698 and PXD069559.

Selection is reproducible with `python scripts/batches/select_argentina_15.py --refresh`. The script uses public PRIDE project/file metadata and local corpus exclusions; `--refresh` may change the ranked batch when PRIDE or corpus contents change.

PXD056191 has an accession-checked evidence dossier in `evidence/PXD056191/`. Its article supports instrument and search settings; deposited F1/F2 CSVs specify Trypsin/P. The RAW-to-CM/AF key and digestion for FC01/2M are not evidenced, so no SDRF was generated.

PXD017347 now has a 36-row approved SDRF in `annotations/`. The deposited merged-results summary identifies the extra `1out10_R1.raw` as part of the same four-run TMT quantification; all four RAW files and nine channels are covered. Parser validation, record reconciliation, fresh independent PASS review, and a hash-bound receipt are recorded in `evidence/PXD017347/`.

PXD069559 has an accession-checked evidence dossier in `evidence/PXD069559/`. Complete MSF results confirm the two sample IDs but contain empty factor assignments; both GAPDH isoforms occur in both result files, so the biological fraction identities remain unknown.

PXD061991 has an accession-checked evidence dossier in `evidence/PXD061991/`. The retrieved `XC04.msf` confirms its own RAW file and search parameters but supplies no embryo-pool key. Its two pooled embryo samples cannot yet be mapped to the six RAW files and their `a`/`b` suffixes.

PXD024698 has an accession-checked evidence dossier in `evidence/PXD024698/` and a 12-run source-only draft in `sandbox/`. Deposited study metadata maps the VC identifiers to RAW files but supplies no run-to-treatment key. The maize silk groups and acquisition method remain unknown. Independent review did not approve the draft, and the parser rejects the unknown mandatory acquisition method.

PXD008263 has an accession-checked evidence dossier in `evidence/PXD008263/`. The twelve JPG-coded RAW files cannot yet be mapped to carbon source and cellular fraction.

PXD014588 has an accession-checked evidence dossier in `evidence/PXD014588/`. PRIDE categorizes 388 files as RAW, but the gel-spot codes cannot be linked to biological samples, times, or replicates from available metadata. All seven unapproved accessions now have explicit evidence gaps in `evidence_triage.tsv`.

PXD047761 now has an approved six-run SDRF in `annotations/` covering the paper-mapped CTRL (JDG05–07) and UBP1-OE (JDG08–10) runs. The publication explicitly supports their digestion, top-12 DDA, tolerances, and modifications. Independent review PASS and the hash-bound receipt are recorded; the three KD runs (JDG11–13) remain out of scope because their preparation and search settings are not directly evidenced. The scoped build tables and independent review are in `evidence/PXD047761/`.

PXD026829 now has an approved five-run cross-linking SDRF in `annotations/`. The PRIDE protocol documents variable methionine oxidation and stepped 27%/30% NCE. The stepped-NCE RAW basename identifies the run to which these values can be assigned; the other four runs have `not available` collision energy because PRIDE run-level QC exposes no collision-energy metric. Parser validation, independent PASS review, and a hash-bound receipt are recorded in `evidence/PXD026829/`.
