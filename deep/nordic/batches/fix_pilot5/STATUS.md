# FIX pilot 5 — corpus-checked

Accessions: `PXD024346`, `PXD037565`, `PXD009519`, `PXD063326`, `PXD051559`  
List: `batches/fix_pilot5/accessions.txt`  
Branch: `deep/nordic/fix_pilot5`  
Re-audit: `python3 scripts/run_nordic_batch.py fix_pilot5`

## Corpus check (`sdrf-tools curated` + local BigBio)

| PXD | datasets/ | sandbox/ | local vs sandbox | curated API |
|-----|-----------|----------|------------------|-------------|
| PXD024346 | no | no | local-only | `[]` |
| PXD037565 | no | draft | **identical** (pre/post fix) | `[]` |
| PXD009519 | no | draft | identical | `[]` |
| PXD063326 | no | draft | identical | `[]` |
| PXD051559 | no | draft | identical | `[]` |

None are in BigBio `datasets/` yet. Four are sandbox leftovers with return criteria in `notes.md`.

## Why audit said `fix`

All five were flagged mainly for `biolrep_all_ones`. Structure rules want **one source ↔ one biolrep value**; distinct samples as distinct sources with `biological replicate=1` is correct. That finding alone is **not** a local repair.

## Actions taken

### PXD037565 — fixed (organism)
- Sandbox note: validate failed on `Ideonella sakaiensis`.
- OLS: NCBITaxon:1547922 label is now **`Pseudideonella sakaiensis`**.
- Updated local + sandbox SDRF (sha256 `ef7a0bbb…`), evidence claim, report, sandbox `notes.md`.
- Still blocked for promote: no file→treatment map (paper closed access).

### PXD024346 — no SDRF edit
- Local-only; structure OK / check CLEAN / score 96.
- Biolrep OK (6 distinct samples).
- Review gate not passed (Lys-C vs Trypsin column dispute). Needs review/contribute path, not mechanical fix.

### PXD009519 — no SDRF edit
- Matches sandbox; review round 1 PASS.
- Technical column dataset (`no_factors` advisory). Filename hints FlashPack vs EasySpray are incomplete for FigS2 runs — do not invent a factor without full map.
- Candidate to promote after confirming sandbox policy (no `notes.md`).

### PXD063326 — blocked on evidence
- Sandbox return criteria: run→mouse / IP-type map. No inventing.

### PXD051559 — blocked on evidence
- Sandbox return criteria: participant + pre/post map. No inventing.

## Do not apply

`sdrf-tools fix` “Not applicable” organism capitalisation — reserved words stay lowercase `not applicable`.
