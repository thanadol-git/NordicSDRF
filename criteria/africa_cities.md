# African countries for the PXD campaign

Narrative reference for African cities tracked in `config.yml` with
`region: africa`. The region overview is `status/plots/africa.svg`
(one horizontal bar per country, same style as Nordic / SEA / South Asia /
Middle East / Central Asia / Oceania). Per-country city charts are
`status/plots/<country>.svg` with pages under `status/markdowns/`. Manifests
appear under `lists/<country>/<city>.txt` when scoped; use the same
`build_manifest.py` path (keyword search, then keep only records that confirm
the country).

Scope: African Union members with any PRIDE keyword signal, plus a few empty
stubs. **Egypt is already under Middle East** (`region: middle_east`) and is
**not** duplicated here. Suggested order is by likely curated PXD count, not
by geography.

**"PRIDE hits"** is `total_records` from the PRIDE Archive v2 full-text search
(`/pride/ws/archive/v2/search/projects?keyword=<term>`), queried 2026-12-01.
The search matches titles, descriptions and affiliation strings, so it both
over-counts (sample geography, demonyms, diaspora, acronyms) and under-counts
(submitters who wrote only the institute name). After a country filter,
**South Africa will dominate**; Nigeria / Kenya / Ghana / Tunisia / Uganda
are the next tier; most of the rest are small or empty.

> **Known traps.** Bare `Mali` (1412) is unusable — MALDI / peptide / surname
> collisions; search `Bamako` only and require `countries: [Mali]`. Bare
> `Guinea` (37) is Papua New Guinea; do not add Guinea without `Conakry` /
> `Guinea-Conakry`. Bare `DRC` (20) is an acronym collision; the full
> `Democratic Republic of the Congo` currently returns 0. `Africa` (513) is
> not a country filter. `Sudan` overlaps South Sudan / sample geography.
> Same rule as Uppsala: fetch `/pride/ws/archive/v2/projects/<PXD>` and
> require the African country in `countries` (or a submitter `country` /
> affiliation string) before screening.

## Country list

| Order | Country | Slug | Cities that matter | PRIDE hits (country name) | Manifest |
|---:|---|---|---|---:|---|
| 1 | South Africa | `south_africa` | Cape Town, Stellenbosch, Johannesburg, Pretoria, Durban | 115 | `lists/south_africa/<city>.txt` |
| 2 | Kenya | `kenya` | Nairobi | 13 | `lists/kenya/nairobi.txt` |
| 3 | Nigeria | `nigeria` | Ibadan, Lagos | 11 | `lists/nigeria/<city>.txt` |
| 4 | Malawi | `malawi` | Lilongwe | 8 | `lists/malawi/lilongwe.txt` |
| 5 | Uganda | `uganda` | Kampala | 7 | `lists/uganda/kampala.txt` |
| 6 | Sudan | `sudan` | Khartoum | 7 | `lists/sudan/khartoum.txt` |
| 7 | Ghana | `ghana` | Accra | 6 | `lists/ghana/accra.txt` |
| 8 | Tunisia | `tunisia` | Tunis | 5 | `lists/tunisia/tunis.txt` |
| 9 | Senegal | `senegal` | Dakar | 5 | `lists/senegal/dakar.txt` |
| 10 | Mozambique | `mozambique` | Maputo | 5 | `lists/mozambique/maputo.txt` |
| 11 | Ethiopia | `ethiopia` | Addis Ababa | 4 | `lists/ethiopia/addis_ababa.txt` |
| 12 | Tanzania | `tanzania` | Dar es Salaam | 4 | `lists/tanzania/dar_es_salaam.txt` |
| 13 | Cameroon | `cameroon` | Yaoundé | 4 | `lists/cameroon/yaounde.txt` |
| 14 | Morocco | `morocco` | Rabat, Casablanca | 2 | `lists/morocco/<city>.txt` |
| 15 | Madagascar | `madagascar` | Antananarivo | 2 | `lists/madagascar/antananarivo.txt` |
| 16 | Mauritius | `mauritius` | Port Louis | 2 | `lists/mauritius/port_louis.txt` |
| 17 | Burkina Faso | `burkina_faso` | Ouagadougou | 2 | `lists/burkina_faso/ouagadougou.txt` |
| 18 | Eswatini | `eswatini` | Mbabane | 2 | `lists/eswatini/mbabane.txt` |
| 19 | Algeria | `algeria` | Algiers | 1 | `lists/algeria/algiers.txt` |
| 20 | Namibia | `namibia` | Windhoek | 1 | `lists/namibia/windhoek.txt` |
| 21 | Rwanda | `rwanda` | Kigali | 1 | `lists/rwanda/kigali.txt` |
| 22 | Zambia | `zambia` | Lusaka | 1 | `lists/zambia/lusaka.txt` |
| 23 | Côte d'Ivoire | `cote_divoire` | Abidjan | 1 (`Ivory Coast`) | `lists/cote_divoire/abidjan.txt` |
| 24 | Gabon | `gabon` | Libreville | 1 | `lists/gabon/libreville.txt` |
| 25 | Liberia | `liberia` | Monrovia | 1 | `lists/liberia/monrovia.txt` |
| 26 | Mali | `mali` | Bamako | 1412 (noise) | `lists/mali/bamako.txt` |
| 27 | Benin | `benin` | Cotonou | 8 (likely noisy) | `lists/benin/cotonou.txt` |
| 28 | Zimbabwe | `zimbabwe` | Harare | 0 | `lists/zimbabwe/harare.txt` (empty) |
| 29 | Botswana | `botswana` | Gaborone | 0 | `lists/botswana/gaborone.txt` (empty) |
| 30 | Libya | `libya` | Tripoli | 0 | `lists/libya/tripoli.txt` (empty) |
| 31 | Angola | `angola` | Luanda | 0 | `lists/angola/luanda.txt` (empty) |
| 32 | DRC | `drc` | Kinshasa | 0 (full name) | `lists/drc/kinshasa.txt` (empty) |

`Africa` as a keyword is not useful (513 mixed hits). Search country /
institute names, then filter on country. Do not search bare `Mali`, `Guinea`,
or `DRC`.

## South Africa — first (by far the largest)

| City | Search terms | Key institutions / facilities | PRIDE hits | Notes |
|---|---|---|---:|---|
| Cape Town | "South Africa", "Cape Town", UCT, "University of Cape Town" | UCT; Groote Schuur; SANBI | 115 / 32 / — / — | Start here. Require `countries: [South Africa]`. |
| Stellenbosch | Stellenbosch | Stellenbosch University | 17 | Strong second node. |
| Pretoria | Pretoria, UP, "University of Pretoria" | University of Pretoria; CSIR | 9 / — / — | Prefer the full university name. |
| Johannesburg | Johannesburg, Wits, "University of the Witwatersrand" | Wits; NICD | 3 | |
| Durban | Durban, UKZN, "University of KwaZulu-Natal" | UKZN | 3 | |

Suggested South Africa start: Cape Town → Stellenbosch → Pretoria → Johannesburg → Durban.

## East, West, and North Africa (after South Africa)

| Country | Search terms | PRIDE hits | Notes |
|---|---|---:|---|
| Kenya | Kenya, Nairobi | 13 / 1 | ICIPE / University of Nairobi likely; confirm country. |
| Nigeria | Nigeria, Ibadan, Lagos | 11 / 3 / 8 | Ibadan (UI / IITA) and Lagos; `Lagos` needs a country check. |
| Ghana | Ghana, Accra | 6 / 1 | |
| Tunisia | Tunisia, Tunis | 5 / 5 | Institut Pasteur de Tunis. |
| Uganda | Uganda, Kampala | 7 / 2 | Makerere. |
| Ethiopia | Ethiopia, "Addis Ababa" | 4 / 0 | |
| Tanzania | Tanzania, "Dar es Salaam" | 4 / 0 | |
| Cameroon | Cameroon, Yaoundé | 4 / 0 | |
| Senegal | Senegal, Dakar | 5 / 0 | Institut Pasteur de Dakar. |
| Morocco | Morocco, Rabat, Casablanca | 2 / 1 / 7 | Bare `Casablanca` is noisy. |
| Algeria | Algeria, Algiers | 1 / 0 | |
| Sudan | Sudan, Khartoum | 7 / 0 | Confirm not sample geography / South Sudan. |

## Building manifests

```bash
python scripts/build_manifest.py south_africa cape_town
python scripts/build_manifest.py south_africa stellenbosch
python scripts/build_manifest.py kenya nairobi
python scripts/build_manifest.py nigeria ibadan
python scripts/update_status.py --no-pride
```

Keep an accession only when the PRIDE record itself confirms the African
country. Refresh `status/plots/africa.svg` with
`python scripts/update_status.py --no-pride`.
