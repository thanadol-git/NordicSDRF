# Pacific-1 batch — Papua New Guinea, Samoa, Tonga, Vanuatu

Branch: `oceania-pacific-1` · queue: [`results/queue/2026-11-30_pacific-1.txt`](../queue/2026-11-30_pacific-1.txt) · table: [`pacific_first_batch.tsv`](pacific_first_batch.tsv)

## Outcome

**0 annotatable.** Every PRIDE keyword hit for these four countries failed the campaign country filter (`countries` / submitter country / affiliation). Manifests stay empty; nothing was written under `annotations/`.

This matches `scripts/build_manifest.py` (2026-11-30): PNG 0/4, Samoa 0/2, Tonga 0/2, Vanuatu 0/1 confirmed.

## Papua New Guinea (`lists/papua_new_guinea/port_moresby.txt`)

| PXD | PRIDE countries | Why blocked |
|---|---|---|
| PXD009105 | Germany | Greifswald hydrothermal-vent metaproteome; PNG not in affiliation. Already in corpus. |
| PXD009157 | United Kingdom | Francis Crick malaria erythrocyte paper; keyword noise. Already in corpus. |
| PXD019817 | Denmark | Aalborg / Steen neonatal plasma; PNG is cohort geography only. Already in corpus. |
| PXD080387 | United States | Boston Children's DIA of **newborns from Papua New Guinea**. Sample origin is PNG; submitter country is US. Out of scope for a PNG-affiliation campaign unless the rule is widened to sample geography. Already in corpus. |

## Samoa (`lists/samoa/apia.txt`)

| PXD | PRIDE countries | Why blocked |
|---|---|---|
| PXD000198 | **American Samoa** | Glaucoma serum study. PRIDE country is the US territory, not independent Samoa; affiliation is Foundation of Ophthalmology Investigation. |
| PXD009712 | United States | Woods Hole Pacific Ocean metaproteomics (`METZYME`); not a Samoa lab. Already in corpus. |

## Tonga (`lists/tonga/nukualofa.txt`)

| PXD | PRIDE countries | Why blocked |
|---|---|---|
| PXD036751 | Italy | Elephant odorant-binding protein; `Tonga` is keyword noise. |
| PXD045586 | India | CSIR-CCMB *M. tuberculosis* phosphorylation; keyword noise. Already in corpus. |

## Vanuatu (`lists/vanuatu/port_vila.txt`)

| PXD | PRIDE countries | Why blocked |
|---|---|---|
| PXD047340 | France | MSAP Lille archaeological proteomics of **South Vanuatu** remains; sample geography, French lab. |

## What would unblock annotation

1. Keep the affiliation rule (current campaign): these countries stay empty until a real local deposit appears.
2. Widen scope to **sample origin** (e.g. treat PXD080387 as PNG): would need an explicit campaign decision, then a fresh review of that accession under Boston Children's metadata — still not a Port Moresby lab.

Fiji was triaged the same way in the Oceania setup (0/8 confirmed) and is outside this batch.
