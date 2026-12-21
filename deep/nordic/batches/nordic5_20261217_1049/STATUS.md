# nordic5_20261217_1049 — status

Accessions: `batches/nordic5_20261217_1049/accessions.txt`  
Branch: `deep/nordic/nordic5_20261217_1049`  
Re-audit: `python3 scripts/run_nordic_batch.py nordic5_20261217_1049`

## Status

Source: audit `fix` queue (5 PXDs, flagged by the new corpus-audit checks plus `review_missing`).

| PXD / SDRF | Gate | Rounds | Rows | Notes |
|-----|------|--------|------|-------|
| PXD004055 | APPROVED | 5 | 339 | Rat lung EGF vs saline: proteome, TiO2, pTyr IP (two sequential IPs as fractions 1/2 of one source), 88-bait peptide pulldowns. Enrichment via EFO:0010806 + factor value[experiment]; pulldown strain/sex/treatment filled |
| PXD004055-A549 | APPROVED | 4 | 6 | New split: the 3 A549 SILAC pTyr runs left out before. Heavy = EGF, inferred from deposited Phospho (STY)Sites (EGFR pY H/L 21-74 in all experiments) |
| PXD006361 | APPROVED | 3 | 327 | U2OS SUMOylation/phospho under MMC and HU (+ATRi/ATMi/CHK1i). SDS PAGE for in-gel FLAG-IP fractions, EFO enrichment terms + factor value[experiment], genotype with clinical-metadata template, SILAC preparation batches, new manifest |
| PXD006932 | APPROVED | 4 | 196 | Q Exactive HF-X vs HF HeLa benchmark (label-free). mqpar.xml tolerances/mods per parameter group, HPLC parent term for offline fractions, characteristics/factor value[mass] for injected load, fraction-26 and PhosOpt mapped per deposited design |
| PXD006932-TMT | APPROVED | 5 | 240 | New split: 24 TMT10 phospho runs left out before. Five unnamed cell lines in duplicate (channel pairs from deposited reporter correlations, factor value[cell line group]); Exp8B/Exp8A as technical replicates 1/2 on HF/HF-X |
| PXD008988 | APPROVED | 4 | 156 | INS-1E nuclei SILAC 0/2/5 min glucose. Fraction numbers, series and HCD read from RAW header sample/method names (replaces the run-order index that failed twice); Lys4 = Label:2H(4) per PD quant method; nucleus; 17 mM |
| PXD008099 | BLOCKED | 0 | 45 | R6/2 vs WT genotype per mouse is not deposited (proteinGroups experiments are 1-45; paper full text not reachable). Not sent to review; see report |


### Audit-flag follow-up (2026-12-21)
Every remaining audit flag was fixed and re-reviewed; all 6 SDRFs carry fresh approved receipts:
- PXD004055: the pTyr eluates a/b are technical replicates 1/2 of one source per rat (no fractions); characteristics[individual] gives the rat; comment[sample preparation batch] gives animal experiment 1/2 (rounds +3).
- PXD004055-A549: preparation batch SILAC experiment E1-E3. Review also corrected the control to saline with a 5 min exposure (Fig S1D) and the instrument to Q Exactive Plus (RAW headers) (rounds +3).
- PXD006932: factor value[experiment] for the deposited sub-studies, so Exp3/Exp6 digests are not pooled (round +1).
- PXD006932-TMT: the ten channels are five cell lines in duplicate (Thermo/LCGC HF-X summary). The pairs are taken from deposited reporter-intensity correlations (126/129N, 127N/129C, 127C/130N, 128N/130C, 128C/131; r 0.87-0.97), giving factor value[cell line group] 1-5. The earlier HeLa call is withdrawn (cell lines unnamed) and the instrument is a comment only. The audit is now clean (round +1).
- PXD006361, PXD008988: `possible_aliquot_split_sources` was an auditor false positive (the flagged sources have different biological replicate numbers). Fixed in sdrf-skills `tools/corpus_audit.py`, with a test; that change is uncommitted there.
- PXD008099: still blocked (`review_missing`).

## Audit

_Refreshed 2026-12-17 09:49 UTC_

| PXD | action | severity | findings |
|-----|--------|----------|----------|
| PXD004055 | `fix` | major | major:characteristic_varies_without_factor; major:review_missing |
| PXD006361 | `fix` | major | major:characteristic_varies_without_factor; major:fractionation_unspecified; minor:multiplex_without_prep_batch; minor:possible_aliquot_split_sources |
| PXD006932 | `fix` | major | info:biolrep_all_ones; major:characteristic_varies_without_factor; major:fractionation_unspecified; major:biolrep_collapsed_within_factor |
| PXD008099 | `fix` | major | major:review_missing |
| PXD008988 | `fix` | major | minor:multiplex_without_prep_batch; minor:possible_aliquot_split_sources; major:review_missing |
