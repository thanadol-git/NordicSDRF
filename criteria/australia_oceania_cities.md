# Australia and Oceania countries for the PXD campaign

Narrative reference for Australia / Oceania cities tracked in `config.yml`
with `region: oceania`. The region overview is `status/plots/oceania.svg`
(one horizontal bar per country, same style as Nordic / SEA / South Asia /
Middle East / Central Asia). Per-country city charts are
`status/plots/<country>.svg` with pages under `status/markdowns/`. Manifests
appear under `lists/<country>/<city>.txt` when scoped; use the same
`build_manifest.py` path (keyword search, then keep only records that confirm
the country).

Scope: Australia, New Zealand, and the Pacific island countries that currently
return any PRIDE keyword hits (Papua New Guinea, Fiji, Samoa, Tonga, Vanuatu).
Smaller Pacific territories with 0 hits (Solomon Islands, French Polynesia,
Guam, …) are left out until a deposit appears. Suggested order is by likely
curated PXD count, not by geography.

**"PRIDE hits"** is `total_records` from the PRIDE Archive v2 full-text search
(`/pride/ws/archive/v2/search/projects?keyword=<term>`), queried 2026-11-30.
The search matches titles, descriptions and affiliation strings, so it both
over-counts (common place names, acronyms, diaspora) and under-counts
(submitters who wrote only the institute name). After a country filter,
**Australia will dominate**; New Zealand is the second real campaign;
the Pacific island countries are stubs.

> **Known traps.** Bare `Australia` (1998) and city names (`Melbourne` 439,
> `Sydney` 305) over-count heavily — Australian researchers abroad, common
> surnames/place collisions, and title keywords. Prefer institute strings
> (`Monash`, `University of Melbourne`, `University of Sydney`, `WEHI`,
> `Garvan`, `QIMR`, `University of Queensland`) plus a hard
> `countries: [Australia]` check. Do **not** search bare `UQ`, `ANU`, or
> `UNSW` alone as the primary term (acronym noise); use the full university
> name. `Perth` and `Wellington` are common place names outside Oceania.
> `Oceania` / `Pacific Islands` as region keywords are not useful (5 / 0).
> Same rule as Uppsala: fetch `/pride/ws/archive/v2/projects/<PXD>` and
> require the country in `countries` (or a submitter `country` / affiliation
> string) before screening.

## Country list

| Order | Country | Slug | Cities that matter | PRIDE hits (country name) | Manifest |
|---:|---|---|---|---:|---|
| 1 | Australia | `australia` | Melbourne, Sydney, Brisbane, Adelaide, Perth, Canberra | 1998 | `lists/australia/<city>.txt` |
| 2 | New Zealand | `new_zealand` | Auckland, Wellington, Dunedin, Christchurch | 97 | `lists/new_zealand/<city>.txt` |
| 3 | Papua New Guinea | `papua_new_guinea` | Port Moresby | 4 | `lists/papua_new_guinea/port_moresby.txt` |
| 4 | Fiji | `fiji` | Suva | 4 | `lists/fiji/suva.txt` |
| 5 | Samoa | `samoa` | Apia | 2 | `lists/samoa/apia.txt` |
| 6 | Tonga | `tonga` | Nukuʻalofa | 2 | `lists/tonga/nukualofa.txt` |
| 7 | Vanuatu | `vanuatu` | Port Vila | 1 | `lists/vanuatu/port_vila.txt` |

`Oceania` / `Pacific Islands` as keywords are not useful. Search city and
institution names, then filter on country.

## Australia — first (by far the largest)

| City | Search terms | Key institutions / facilities | PRIDE hits | Notes |
|---|---|---|---:|---|
| Melbourne | Melbourne, Monash, "University of Melbourne", WEHI, "Walter and Eliza Hall" | University of Melbourne; Monash; WEHI; Peter Mac | 439 / 199 / 338 / 34 / 64 | Start here. Prefer institute terms + `countries: [Australia]`. |
| Sydney | Sydney, "University of Sydney", UNSW, Garvan, Macquarie | University of Sydney; UNSW; Garvan; Macquarie | 305 / 164 / 39 / 11 / 103 | Bare `UNSW` / `Macquarie` need the country filter. |
| Brisbane | Brisbane, "University of Queensland", QIMR | UQ; QIMR Berghofer; Griffith | 55 / 127 / 24 | Prefer full `University of Queensland` over bare `UQ` (89, noisy). |
| Adelaide | Adelaide, Flinders | University of Adelaide; Flinders; SAHMRI | 38 / 8 | |
| Perth | Perth, "University of Western Australia" | UWA; Curtin; Murdoch | 17 / 33 | Bare `Perth` collides with other places — require country / UWA. |
| Canberra | Canberra, "Australian National University" | ANU; CSIRO sites | 3 / 6 | Prefer the full university name over bare `ANU` (103, noisy). `CSIRO` (12) is national, not Canberra-only. |

Suggested Australia start order: Melbourne → Sydney → Brisbane → Adelaide → Perth → Canberra.

## New Zealand

| City | Search terms | Key institutions / facilities | PRIDE hits | Notes |
|---|---|---|---:|---|
| Auckland | Auckland, "University of Auckland", "New Zealand" | University of Auckland; Auckland UniServices | 25 / 9 / 97 | Country term is the safest net; city + institute for split manifests. |
| Wellington | Wellington, "Victoria University of Wellington", Massey | Victoria University of Wellington; Massey (multi-campus) | 36 / 18 / 2 | Bare `Wellington` is noisy (other places / surnames). |
| Dunedin | Dunedin, "University of Otago" | University of Otago | 3 / 16 | Otago is the main NZ proteomics deposit source in samples. |
| Christchurch | Christchurch, "University of Canterbury" | University of Canterbury; Otago Christchurch | 10 / — | Confirm country before keeping. |

## Papua New Guinea, Fiji, Samoa, Tonga, Vanuatu

| Country | Search terms | PRIDE hits | Confirmed (2026-11-30) | Notes |
|---|---|---:|---:|---|
| Papua New Guinea | "Papua New Guinea", "Port Moresby" | 4 / 0 | 0 | pacific-1: all 4 rejected (sample geography / foreign labs). |
| Fiji | Fiji, Suva | 4 / 4 | 0 | 0/8 confirmed after country filter. |
| Samoa | Samoa | 2 | 0 | pacific-1: American Samoa + Woods Hole; not independent Samoa labs. |
| Tonga | Tonga | 2 | 0 | pacific-1: keyword collisions only. |
| Vanuatu | Vanuatu | 1 | 0 | pacific-1: French archaeology sample geography. |

Manifests stay empty. Triage: `results/oceania/pacific_first_batch.md`.

## Building manifests

```bash
python scripts/build_manifest.py australia melbourne
python scripts/build_manifest.py australia sydney
python scripts/build_manifest.py new_zealand auckland
python scripts/build_manifest.py new_zealand dunedin
python scripts/update_status.py --no-pride
```

Keep an accession only when the PRIDE record itself confirms the Australia /
Oceania country. Refresh `status/plots/oceania.svg` with
`python scripts/update_status.py --no-pride`.
