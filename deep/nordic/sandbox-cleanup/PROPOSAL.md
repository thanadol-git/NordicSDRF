# Proposal: remove superseded Nordic sandbox entries

From the Nordic corpus audit (2623 accessions) against BigBio `main` `a2dfd38608` (2026-12-29), with corrected audit rules (sdrf-skills `96ea0b1`: blocker-only sandbox folders are kept, not proposed for deletion). An entry is listed when `sandbox/<ACC>/` exists **and** `datasets/<ACC>/` exists. Full list: [`candidates-20261229.tsv`](candidates-20261229.tsv).

| Category | Count | Proposed action |
|---|---:|---|
| `superseded` | 105 | remove `sandbox/<ACC>/`: every run in the sandbox draft is annotated in `datasets/` |
| `identical` | 3 | remove `sandbox/<ACC>/`: the sandbox SDRF is byte-identical to `datasets/` |
| `note-only` | 8 | remove, or keep only if the note still explains runs missing from `datasets/` (check each) |
| `review` | 12 | **do not remove as-is**: the sandbox annotates runs `datasets/` lacks; promote those runs, or trim the sandbox to them (as in #13074) |
| `open-pr` | 7 | cleanup PR already open (#13067, #13069–#13074) |

Precedent: maintainer PR #10652 ("Remove sandbox/PXD065565, now published in datasets/"). Suggested route: one bulk PR per category after a maintainer OK, rather than ~110 single PRs. Sandbox folders that hold only a `BLOCKED.md` for an accession **not** in `datasets/` are deliberate blocker records and are excluded.

## `review` entries (sandbox covers runs not in datasets/)

| Accession | Detail |
|---|---|
| PXD000499 | sandbox annotates 3 run(s) not in datasets/ (e.g. 110706GiovanninuclC1.wiff) |
| PXD004108 | sandbox annotates 200 run(s) not in datasets/ (e.g. 20110629_01_CytA1.raw) |
| PXD007995 | sandbox annotates 36 run(s) not in datasets/ (e.g. Emma_H1602_349.raw) |
| PXD009353 | sandbox annotates 12 run(s) not in datasets/ (e.g. Tg1_CHCA_02TFA.zip) |
| PXD016811 | sandbox annotates 6 run(s) not in datasets/ (e.g. ElenaO_20131025_Bacteria_WT1_1ul_4h.mgf) |
| PXD053450 | sandbox annotates 29 run(s) not in datasets/ (e.g. Myocardial_tissue_A2.raw) |
| PXD056609 | sandbox annotates 1 run(s) not in datasets/ (e.g. 2024-02-15_NRL4485_slide2_lipid_neg_timsON.zip) |
| PXD062414 | sandbox annotates 83 run(s) not in datasets/ (e.g. BBH148_Hela_06_BA4_4-14-2023_15-56-24_9865.d.zip) |
| PXD069055 | sandbox annotates 18 run(s) not in datasets/ (e.g. Fusion_210209_45.raw) |
| PXD069382 | sandbox annotates 1 run(s) not in datasets/ (e.g. Ana IP 6 repeated_Slot1-24_1_247.d) |
| PXD071196 | sandbox annotates 4 run(s) not in datasets/ (e.g. RB_210324_EBVA2_IP_20ACN5mMNH4OH.raw) |
| PXD078037 | sandbox annotates 1 run(s) not in datasets/ (e.g. 20260303_ENO5_AST5_ION5CM_80SPD_HAC_SingleNuclei_t) |

## `note-only` entries

| Accession | Sandbox files |
|---|---|
| PXD003637 | BLOCKED.md PXD003637.evidence.json |
| PXD004082 | BLOCKED.md PXD004082.evidence.json |
| PXD010086 | BLOCKED.md PXD010086.evidence.json |
| PXD010265 | BLOCKED.md PXD010265.evidence.json |
| PXD012081 | BLOCKED.md PXD012081.evidence.json |
| PXD021338 | BLOCKED.md PXD021338.evidence.json |
| PXD041619 | BLOCKED.md PXD041619.evidence.json |
| PXD069119 | BLOCKED.md PXD069119.evidence.json |

## Draft message for the maintainers (not posted)

> The Nordic audit finds 108 sandbox folders whose drafts are fully covered by `datasets/` (list attached). Would you prefer one bulk PR that removes them, split by who authored the sandbox entry, or should we leave sandbox cleanup to you? 12 more sandbox entries annotate runs that `datasets/` lacks; we would leave those or promote the missing runs case by case.

## Posted

Asked the maintainers on BigBio #8722 (2026-12-29): https://github.com/bigbio/sdrf-annotated-datasets/issues/8722#issuecomment-8191514655
