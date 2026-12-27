# nordic5_20261226_1231 — status

Accessions: `batches/nordic5_20261226_1231/accessions.txt`  
Branch: `nordic5_20261226_1231` (worktree `.claude/worktrees/nordic5_20261226_1231`)  
Re-audit: `python3 scripts/run_nordic_batch.py nordic5_20261226_1231`

## Status

Source: refreshed Nordic `annotate` queue, next five PXDs absent from BigBio upstream `main` (datasets/ and sandbox/) with no open BigBio PR and in no earlier batch (checked 2026-12-26 12:31). One worker agent per PXD in parallel; each SDRF passed a fresh-context `sdrf-adversarial-review` with approval recorded in the review gate. Partly sourced datasets are split into a reviewed sibling and a blocked draft.

| PXD / SDRF | Gate | Rounds | Rows | Notes |
|-----|------|--------|------|-------|
| PXD016803 | APPROVED | 1 | 132 | THP-1 TMT6 sets 1-2 (Table 1 channel map); P1 soluble / P2 microsomal from .msf marker PSMs; Q Exactive from headers |
| PXD016803-sets34 | BLOCKED | — | 144 | TMT sets 3-4 not described in the paper; see `annotations/PXD016803.BLOCKED.md` |
| PXD016811-labelfree | APPROVED | 2 | 6 | Streptomyces WT / scr5239 deletion / overexpression; MGFs show CID ion-trap + HCD Orbitrap per precursor (LTQ Orbitrap) |
| PXD016811-tmt | BLOCKED | — | 12 | TMT channel -> strain map not sourced; see `annotations/PXD016811.BLOCKED.md` |
| PXD018694-proteome | APPROVED | 2 | 1304 | Mouse ESC iTRAQ (maXis impact), Fig. 1a channel map; leaf templates only |
| PXD018694-phospho | APPROVED | 2 | 748 | TMT phospho (Q Exactive HF-X), Methods channel map |
| PXD019654-qc | APPROVED | 1 | 28 | SILAC heavy QC; FAIMS -50/-70 V as technical replicates |
| PXD019654-methylome | APPROVED | 2 | 388 | PTMScan methyl enrichments; heavy Met label Variable in Methylome_1, Fixed in 2-4 per MaxQuant |
| PXD019654-folate | APPROVED | 2 | 45 | Heavy Met / Ser labels from PRIDE processing text; Ser-7 and serine-derived methyl shifts have no UNIMOD term |
| PXD020548-latestage | APPROVED | 1 | 84 | Lung cancer DIA, Supplementary Table 10 per sample; per-patient biological replicate; coded LB IDs |
| PXD020548-library | APPROVED | 1 | 80 | DDA library from one 129-tumour pool, two fractionated aliquots |
| PXD020548-discovery | BLOCKED | — | 144 | Plate-well file -> tumour ID map not deposited; see `annotations/PXD020548-discovery.BLOCKED.md` |

Tool note: `sdrf-tools check` reports valid UNIMOD terms as hallucinated because its OLS lookup returns nothing for UNIMOD accessions (reviewer, PXD019654).


## Audit

_Refreshed 2026-12-27 17:31 UTC_

| PXD | action | severity | findings |
|-----|--------|----------|----------|
| PXD016803 | `review` | major | info:biolrep_all_ones; minor:no_factors; info:biolrep_all_ones; major:review_missing |
| PXD016811 | `review` | major | info:biolrep_all_ones; minor:no_factors; info:review_approved; major:review_missing |
| PXD018694 | `promote` | info | info:review_approved; info:review_approved |
| PXD019654 | `promote` | info | info:review_approved; info:review_approved; info:review_approved |
| PXD020548 | `review` | major | minor:no_factors; minor:no_factors; major:review_missing; info:review_approved |
