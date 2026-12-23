# nordic5_20261223_1335 — status

Accessions: `batches/nordic5_20261223_1335/accessions.txt` (PXD072589)  
Branch: `nordic5_20261223_1335`  
Audit before / after: `audit_before.tsv`, `audit_after.tsv` (`sdrf-tools audit-corpus` against a bigbio snapshot holding the sandbox draft)

## Status

Source: Nordic deep-fix queue (batch 6, last actionable `fix` item). PXD072589 had no local SDRF; it was built from the bigbio sandbox draft (911 rows, 196 files) plus deposited evidence. The study was split into 7 SDRFs, worked by 4 parallel agents; each SDRF passed a fresh-context independent review (`sdrf-adversarial-review`), with approval recorded in the review gate. The 7 SDRFs cover all 196 deposited run files exactly once.

| SDRF | Gate | Review rounds | Rows | Notes |
|-----|------|--------|------|-------|
| PXD072589-diahs | APPROVED | 1 | 55 | ALI-CO d150/d90 + FBO d100 (H9 CVCL_9773, IMR90-4 CVCL_C437), 5 centrifugation fractions, timsTOF Pro diaPASEF; one source per specimen × fraction; techrep = workflow replicate (paper: single preparation, replicates not independent); `subcellular fraction`, `organoid type`, `sampling time` mirror factors |
| PXD072589-diahs-cortex | APPROVED | 1 | 20 | Human neocortex (non-tumorous, glioma surgery), 5 fractions × 4 techreps; donor age/sex not available; split off because `cell line` takes no reserved word |
| PXD072589-diamm | APPROVED | 1 | 56 | Mouse C57BL/6J P2 + W8: 40 Exploris 480 DIA (RAW headers) + 16 Percoll timsTOF; 14 sources; 3 RAW header/file-name mismatches kept per DIA-NN output + correlation |
| PXD072589-tmt90-proteome | APPROVED | 2 | 180 | ALI-CO d90 TMTpro 12ch (126–132N), 15 hpHRP fractions, Eclipse; channel map from .msf study factors; 4 condition sources (P5000/P12000 × control/KCl); prep batch `ALICO_D90_TMTpro_mix1`; MS2 0.05 Da (draft's 0.8 Da/SPS-MS3 not in deposit) |
| PXD072589-tmt90-phospho | APPROVED | 3 | 180 | Same mix, TiO2 phospho; 132N read from .msf (draft had filled it from a block pattern) |
| PXD072589-tmt150-proteome | APPROVED | 1 | 240 | ALI-CO d150 TMTpro 12ch, 20 fractions; Orbitrap Fusion Lumos per all RAW headers and .msf (paper/PRIDE say Eclipse); every RAW matched to PD input by byte size (incl. f4) |
| PXD072589-tmt150-phospho | APPROVED | 1 | 180 | 15 fractions; f8–f10 "rescue" re-runs are the only deposited versions (fractions 8–10, techrep 1); 128C read from .msf; variable Deamidated N per search |

## Draft audit findings resolved

- 360 duplicate coordinates: one source per biological sample/condition; NM and phospho layers in separate files (same TMT mix, shared sources).
- 65 files with >1 technical replicate: techrep now constant per file (TMT: 1; DIA: workflow replicate per file).
- Multiplex without prep batch: `comment[sample preparation batch]` per plex.
- Biological replicate 1 everywhere: confirmed by the paper ("single preparation for each source"; replicates "do not represent independent biological samples").

## Audit after

PXD072589: action `promote`, severity `info` (`review_approved` for all 7; `biolrep_all_ones` for diahs/diahs-cortex/diamm, justified above).

## Review notes

- tmt90 round 1 (both files): per-channel sources with biorep 1–3 contradicted the paper → collapsed to 4 condition sources, biorep 1.
- tmt90-phospho round 2: reviewer asked for techrep 1/2/3 per channel; rejected because the corpus audit flags `techrep_varies_within_file` (major). Manifest now states the explicit channel → aliquot map; round 3 PASS.

## Known tool false positives (recorded in manifests)

- `sdrf-tools check`: Met-loss (UNIMOD:765) flagged as hallucinated (DIA files).
- `reconcile`: PRIDE lists TMT (label-free splits), Exploris 480 / Eclipse (instrument per RAW headers), "brain" vs cerebral cortex.

## Open items

- tmt150: original file names say `P&deglyco` and the phospho search allows Deamidated N, but the paper never describes deglycosylation (limitation, not annotated).
- tmt90/tmt150 non-modified control/KCl labels inferred from the phospho .msf of the same mix (same S1–S12 channel IDs).
- Optional enrichments suggested by reviewers: KCl dose/duration (76.2 mM, 15 s), missed cleavages, ontology-backed names for `subcellular fraction` / `organoid type`.
