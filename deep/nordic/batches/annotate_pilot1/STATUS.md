# annotate_pilot1 — status

Accessions: `batches/annotate_pilot1/accessions.txt`  
Branch: `deep/nordic/annotate_pilot1`  
Re-audit: `python3 scripts/run_nordic_batch.py annotate_pilot1`

## Status

| PXD | Gate | BigBio PR | Review rounds | Rows | Notes |
|-----|------|-----------|---------------|------|-------|
| PXD000187 | APPROVED | [#7350](https://github.com/bigbio/sdrf-annotated-datasets/pull/7350) | 4 | 70 | Honeybee crop LAB secretome; species from NCBI strain synonyms; per-band stressor not deposited (treatment `not available`); run `Hma5_2` names an unlisted strain |
| PXD000281 | APPROVED | [#7351](https://github.com/bigbio/sdrf-annotated-datasets/pull/7351) | 1 | 1152 | MCF7 vs MCF7/LCC2 × vehicle/E2/4-OHT/fulvestrant, iTRAQ8plex (S5 channel map; E2 on 115/116 by elimination); MALDI/Q-TOF iTRAQ4 data only as zips, not covered |
| PXD000307 | APPROVED | [#7352](https://github.com/bigbio/sdrf-annotated-datasets/pull/7352) | 2 | 12 | LCD type 1 siblings (A546D/P551Q) vs pooled stroma control; paper found via Europe PMC (not linked in PRIDE) |
| PXD000318 | APPROVED | [#7353](https://github.com/bigbio/sdrf-annotated-datasets/pull/7353) | 3 | 194 | Spider venom/silk/tissues (Supp. Table 11); dragline vs egg-case run unresolved (kept as separate samples) |
| PXD000401 | APPROVED | [#7354](https://github.com/bigbio/sdrf-annotated-datasets/pull/7354) | 5 | 225 | CSF blood-contamination (label-free GeLC + in-solution) + rostro-caudal gradient iTRAQ4plex (channel map from deposited Spectrum Mill output); reference = `SN=` pool of the 7 RCG samples; reconcile BLOCKER is a mixed-design false positive |

Tool note: `parse_sdrf convert-openms` (installed sdrf-pipelines) rejects spec labels `iTRAQ113..121` (case-sensitive `ITRAQ` match); affects PXD000281/PXD000401, diagnostic upper-cased run converts.


## Audit

_Refreshed 2026-12-15 08:33 UTC_

| PXD | action | severity | findings |
|-----|--------|----------|----------|
| PXD000187 | `annotate` | info | — |
| PXD000281 | `annotate` | info | — |
| PXD000307 | `annotate` | info | — |
| PXD000318 | `annotate` | info | — |
| PXD000401 | `annotate` | info | — |
