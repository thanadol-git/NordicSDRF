# nordic5_20261217_1049 — status

Accessions: `batches/nordic5_20261217_1049/accessions.txt`  
Branch: `deep/nordic/nordic5_20261217_1049`  
Re-audit: `python3 scripts/run_nordic_batch.py nordic5_20261217_1049`

## Status

Source: audit `fix` queue (5 PXDs, flagged by the new corpus-audit checks plus `review_missing`).

| PXD / SDRF | Gate | Rounds | Rows | Notes |
|-----|------|--------|------|-------|
| PXD004055 | APPROVED | 2 | 339 | Rat lung EGF vs saline: proteome, TiO2, pTyr IP (two sequential IPs as fractions 1/2 of one source), 88-bait peptide pulldowns. Enrichment via EFO:0010806 + factor value[experiment]; pulldown strain/sex/treatment filled |
| PXD004055-A549 | APPROVED | 1 | 6 | New split: the 3 A549 SILAC pTyr runs left out before. Heavy = EGF, inferred from deposited Phospho (STY)Sites (EGFR pY H/L 21-74 in all experiments) |
| PXD006361 | APPROVED | 3 | 327 | U2OS SUMOylation/phospho under MMC and HU (+ATRi/ATMi/CHK1i). SDS PAGE for in-gel FLAG-IP fractions, EFO enrichment terms + factor value[experiment], genotype with clinical-metadata template, SILAC preparation batches, new manifest |
| PXD006932 | APPROVED | 3 | 196 | Q Exactive HF-X vs HF HeLa benchmark (label-free). mqpar.xml tolerances/mods per parameter group, HPLC parent term for offline fractions, characteristics/factor value[mass] for injected load, fraction-26 and PhosOpt mapped per deposited design |
| PXD006932-TMT | APPROVED | 3 | 240 | New split: 24 TMT10 phospho runs left out before. HeLa (PRIDE protocol), one source per channel, Exp8B/Exp8A as technical replicates 1/2 on HF/HF-X; the ten conditions are not deposited |
| PXD008988 | APPROVED | 4 | 156 | INS-1E nuclei SILAC 0/2/5 min glucose. Fraction numbers, series and HCD read from RAW header sample/method names (replaces the run-order index that failed twice); Lys4 = Label:2H(4) per PD quant method; nucleus; 17 mM |
| PXD008099 | BLOCKED | 0 | 45 | R6/2 vs WT genotype per mouse is not deposited (proteinGroups experiments are 1-45; paper full text not reachable). Not sent to review; see report |


### Re-audit after review (2026-12-21)
All 6 SDRFs carry approved review-gate receipts. Remaining audit flags are accepted by the reviewers and documented in the manifests:
- PXD004055: `fractionation_unspecified` (major). The two sequential anti-pTyr IP eluates of one rat are fractions 1/2 of one source (reviewer round 1 asked for this); no fractionation-method term fits a sequential IP.
- PXD004055-A549: `multiplex_without_prep_batch` (minor). Each of the 3 files is its own SILAC pair (experiments E1-E3).
- PXD006932-TMT: `biolrep_collapsed_within_factor` (major). The same TMT10 plex was measured on HF and HF-X; one source per channel, the instrument is the factor (reviewer round 2 asked for this).
- PXD006361, PXD008988: `possible_aliquot_split_sources` (minor). rep1-rep4 are independent biological replicates (paper / msf replicate folders).
- PXD008099: `review_missing`. Blocked, not sent to review.


## Audit

_Refreshed 2026-12-17 09:49 UTC_

| PXD | action | severity | findings |
|-----|--------|----------|----------|
| PXD004055 | `fix` | major | major:characteristic_varies_without_factor; major:review_missing |
| PXD006361 | `fix` | major | major:characteristic_varies_without_factor; major:fractionation_unspecified; minor:multiplex_without_prep_batch; minor:possible_aliquot_split_sources |
| PXD006932 | `fix` | major | info:biolrep_all_ones; major:characteristic_varies_without_factor; major:fractionation_unspecified; major:biolrep_collapsed_within_factor |
| PXD008099 | `fix` | major | major:review_missing |
| PXD008988 | `fix` | major | minor:multiplex_without_prep_batch; minor:possible_aliquot_split_sources; major:review_missing |
