# nordic5_20261223_0915 — status

Accessions: `batches/nordic5_20261223_0915/accessions.txt`
Branch: `nordic5_20261223_0915` (worktree `nordic5-fix5-b14af5`)
Audit: `sdrf-tools audit-corpus --root <bigbio main snapshot> --accessions accessions.txt --local-annotations annotations --tsv` → `audit_before.tsv` (before) / `audit.tsv` (after; sandbox-only snapshot for PXD004108/PXD054682)

## Status

8 SDRFs (5 PXDs) are review-approved; 1 sub-SDRF is BLOCKED.

| PXD | File(s) | Gate | Rounds | Notes |
|-----|---------|------|--------|-------|
| PXD070310 | `PXD070310` (200, DS2/DS3 cell lines) | APPROVED | 2 | Factors for genetic modification / treatment / cell line / sample preparation method; clinical-metadata template; DS2 de-pseudo-replicated to one culture per cell line (TR 1–16 across 8 enrichment arms); DS3 biorep 1–4 per group; mods/tolerances from both mqpar.xml. Round 1 failed on scope (DS1 unannotated). |
| PXD070310 | `-ds1` (272, new, synthetic ADPr peptides) | APPROVED | 2 | Material type synthetic; treatment + sampling time factors from run names and Methods; mods from the deposited Skyline document. Round 1 failed: Fig. 1D pH8 = Tris-HCl pH 8.5. |
| PXD075810 | `PXD075810` (56, DS3R total proteome) | APPROVED | 2 | cytokine/doxycycline factors → treatment + compound with mirroring characteristics; dia-acquisition + clinical-metadata; mods/tolerances from DIA-NN log; `_x` = TR2 (scan window 302–998, RAW headers). Round 1 failed on scope. |
| PXD075810 | `-synthetic` (228, new, DS1R+DS2R) | APPROVED | 1 | Af1521 WT/mutant, temperature, pH, time, bead-wash enrichment factors; n=6 technical replicates per legend; mods from Skyline documents. |
| PXD075810 | `-invitro` (96, new, DS4R recombinant PARP1) | APPROVED | 1 | PARP1 WT/E988K, lysis pH, IAA, digestion mode; reviewer confirmed token readings from deposited MaxQuant evidence.txt; search settings from mqpar.xml. |
| PXD078037 | `PXD078037` (163, 5 main-figure series) | APPROVED | 2 | One source per microdissected region (biorep 1..n per group); Fig. 6–7 patients from PMC Table 2 (mapping inferred, supported by ERBB2/PGR); Fig. 4 duplicate deposit tumor_05 = tumor_08 dropped, `PureBlank_03` = tumor nucleus 6 (RAW headers + zip CRC). 345 optimisation/collection/blank runs out of scope (declared). |
| PXD004108 | `-dia` (8, new, Q Exactive HF DIA) | APPROVED | 1 | 4 Luc vs 4 Nedd4-1 knockdown mice from the Skyline Condition annotation; windows 385–1262 m/z ×38 from the .sky file. |
| PXD004108 | `-itraq` (200 runs, iTRAQ 8-plex) | **BLOCKED** | 1 (FAIL) | Channel→sample map (PH vs sham × time) for 114–121 not deposited; paper paywalled, no PMCID, channel-evidence 0 verified. See `annotations/PXD004108-itraq.BLOCKED.md`. Draft kept out of the repo. |
| PXD054682 | `PXD054682` (501, 93 RAW, new) | APPROVED | 1 | Enrichment process EFO terms + factor; TMTpro plex names in sample preparation batch; channel maps and mods from 9 deposited PD .msf files; pooled-membrane aliquots = technical replicates; flow-through = fraction 13 (positional, disclosed). |

## Follow-ups (minor, non-blocking reviewer findings)

- PXD070310: ancestry from Cellosaurus (A549/U2OS Caucasian, HeLa African American); U2OS organism part `bone element`; optional developmental stage.
- PXD070310-ds1: Amidated C-term → Fixed (Methods); drop inert Carbamidomethyl; optionally split temperature/macrodomain out of the treatment string.
- PXD075810: `characteristics[cellosaurus name]`; "no cytokine" instead of "untreated" for DOX-only rows; ancestry.
- PXD075810-synthetic: drop inert Carbamidomethyl; `untreated` instead of `untreated stock control`.
- PXD075810-invitro: if the Fig. S9 legend shows independent reactions, make biorep 1–4; TCEP is only buffer-borne.
- PXD078037: optional sibling SDRF for the Fig. 1 optimisation runs, Fig. 2 collection tests and Fig. 4 blanks.
- PXD004108-dia: acquisition method as `NT=Data-independent acquisition;AC=PRIDE:0000450`; hepatectomy status unknown.
- PXD004108-itraq: unblock with the channel map from the Dev Cell STAR Methods / Table S1 or the submitters.
- Review gate keeps `annotations/PXD004108-itraq.sdrf.tsv` as PENDING (deleted); harmless.

Any change to an approved SDRF needs a fresh review.

## Audit

_Refreshed 2026-12-23 (after approvals), `audit.tsv`_

| PXD | action | severity | findings |
|-----|--------|----------|----------|
| PXD070310 | `promote` | info | biolrep_all_ones (ds1, synthetic, expected); review_approved ×2 |
| PXD075810 | `promote` | info | biolrep_all_ones ×2 (synthetic/invitro, expected); review_approved ×3 |
| PXD078037 | `promote` | info | review_approved |
| PXD004108 | `promote` | info | review_approved (dia); itraq BLOCKED.md |
| PXD054682 | `promote` | info | review_approved |
