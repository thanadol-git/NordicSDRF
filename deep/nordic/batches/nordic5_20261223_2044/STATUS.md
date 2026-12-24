# nordic5_20261223_2044 — status

Accessions: `batches/nordic5_20261223_2044/accessions.txt`  
Branch: `nordic5_20261223_2044`  
Re-audit: `python3 scripts/run_nordic_batch.py nordic5_20261223_2044`

## Status

Source: Nordic `annotate` queue (missing locally and in BigBio), first ten PXDs without local files. One worker agent per PXD ran in parallel; each SDRF passed a fresh-context `sdrf-adversarial-review` reviewer and its approval is recorded in the review gate.

| PXD / SDRF | Gate | Review rounds | Rows | Notes |
|-----|------|--------|------|-------|
| PXD000444 | APPROVED | 4 | 195 | In-vitro peptidase assay (Arabidopsis OOP / PreP1 / control x substrate peptides); organism per substrate source (Table 1); `enzyme substrate` factor (NCIT:C180669); ms-proteomics only; 2013 a/b/c = analytical triplicates (SI); condition key reversed between series; condition-4 runs treatment `not available` |
| PXD000457 | APPROVED | 2 | 50 | Cholesteatoma vs ear tissues, pool set 2 only deposited (5 tissue pools x 10 SDS-PAGE fractions); reagents TCEP / IAA from Methods S1; two `_XX` files kept as C/U by vial order |
| PXD000531 | APPROVED | 1 | 1152 | Pleural effusion iTRAQ8 (mesothelioma vs lung adenocarcinoma, benign pools, internal standard); channel map from Fig. 2; age not linked to channels |
| PXD000532 | APPROVED | 3 | 27 | Aspen WT / AS-SOD9 / AS-SOD24 pools x 9 m/z windows (fractions, `NT=gas-phase fractionation`, no PRIDE term exists); ms-proteomics + plants; age 12W |
| PXD000604 | APPROVED | 2 | 672 | Microsomal-fraction iTRAQ8, adenoma vs carcinoma; channel map from Tables S5/S6; `last follow up` vs `survival time` per Table 1; `microsomal fraction` free text (GO:0005792 obsolete) |
| PXD001411 | APPROVED | 1 | 22 | Palaeoproteomics (Toxodon, Macrauchenia and references); instruments per RAW header (Q Exactive, maXis, maXis HD); elastase = MS:1001915 (enzyme source unstated) |
| PXD001500 | APPROVED | 3 | 480 | Mouse HSC / progenitors, poly(I:C) vs PBS, WT vs IFNAR-/-, dimethyl 2-plex; WT channel map inferred from interferon-protein ratios; KO treatment `not available`; FACS gates in manifest (enrichment process FACS) |
| PXD001686 | APPROVED | 1 | 2808 | Breast tumour interstitial fluid TMT10 (4 sets x 72 HiRIEF fractions); channel map from ELELAB/Proteomics-TIF history (commit 09512ef8) |
| PXD001810-exp1 | APPROVED | 5 | 84 | SUMO-2 SILAC experiment 1 (Velos, CID + HCD series as technical replicates); CTRL vs MMS mix in `sample preparation batch`; clinical-metadata for dose / genetic modification / exposure duration / compound |
| PXD001810-exp2 | APPROVED | 5 | 60 | SUMO-2 SILAC experiment 2 (Q Exactive, L/M/H) |
| PXD001810-sites | APPROVED | 5 | 16 | SUMO-2 site arm, label-free; cell line CVCL_RJ62 |
| PXD001682 | BLOCKED | — | — | iTRAQ8 channel-to-sample key not deposited or published; see `annotations/PXD001682.BLOCKED.md` |

## Audit after

All ten PXDs: action `promote` (PXD001682 `inspect`, blocked). Minor only: PXD000531/PXD000604 no `sample preparation batch`; PXD001686 internal standard split across 4 source names (one source name per set is required by `structure`).

## Known tool false positives (recorded in manifests)

- `sdrf-tools check`: Amidated (UNIMOD:2), QQTGG / Pyro-QQTGG (UNIMOD:2082/2083), DIMETHYL0/DIMETHYL4 labels.
- `convert-openms`: rejects `iTRAQ113..121` (case-sensitive), dimethyl labels, and `not available` fragment tolerance (PXD001810-exp1).
- `reconcile`: elastase vs trypsin (PXD001411), SILAC vs label-free arms (PXD001810-sites).

## Audit

_Refreshed 2026-12-24 22:58 UTC_

| PXD | action | severity | findings |
|-----|--------|----------|----------|
| PXD000444 | `promote` | info | info:review_approved |
| PXD000457 | `promote` | info | info:biolrep_all_ones; info:review_approved |
| PXD000531 | `promote` | minor | minor:multiplex_without_prep_batch; minor:possible_aliquot_split_sources; info:review_approved |
| PXD000532 | `promote` | info | info:review_approved |
| PXD000604 | `promote` | minor | minor:multiplex_without_prep_batch; info:review_approved |
| PXD001411 | `promote` | info | info:review_approved |
| PXD001500 | `promote` | info | info:review_approved |
| PXD001682 | `inspect` | info | — |
| PXD001686 | `promote` | minor | minor:possible_split_reference_sources; info:review_approved |
| PXD001810 | `promote` | info | info:review_approved; info:review_approved; info:review_approved |
