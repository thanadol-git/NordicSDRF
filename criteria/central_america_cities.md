# Central America countries for the PXD campaign

Narrative reference for Central American cities tracked in `config.yml` with
`region: central_america`. The region overview is
`status/plots/central_america.svg` (one horizontal bar per country, same style
as the other campaign regions). Per-country city charts are
`status/plots/<country>.svg` with pages under `status/markdowns/`. Manifests
appear under `lists/<country>/<city>.txt` when scoped; use the same
`build_manifest.py` path (keyword search, then keep only records that confirm
the country).

Scope: the seven isthmus countries — Guatemala, Belize, El Salvador, Honduras,
Nicaragua, Costa Rica, Panama. **Mexico is North America** and is **not**
included here. Caribbean islands are out of scope for this region (**Cuba** and
other islands live under `region: caribbean`). Suggested order is by likely
curated PXD count, not by geography.

**"PRIDE hits"** is `total_records` from the PRIDE Archive v2 full-text search
(`/pride/ws/archive/v2/search/projects?keyword=<term>`), queried 2026-12-02.
The search matches titles, descriptions and affiliation strings, so it both
over-counts (common place names, diaspora) and under-counts (institute-only
affiliations). After a country filter this region is **very small**: Costa Rica
and Panama are the only countries with a clear keyword signal; most others are
empty stubs kept for the overview.

> **Known traps.** Bare `San Jose` / `San José` (1762 / 35) is dominated by
> California and other places — never use bare `San Jose` as a primary term;
> use `Costa Rica` and require `countries: [Costa Rica]`. Bare `Panama` (7)
> can still collide with canal / sample-geography papers. `Central America` as
> a region keyword is not useful (3). Same rule as Uppsala: fetch
> `/pride/ws/archive/v2/projects/<PXD>` and require the Central American country
> in `countries` (or a submitter `country` / affiliation string) before
> screening.

## Country list

| Order | Country | Slug | Cities that matter | PRIDE hits (country name) | Manifest |
|---:|---|---|---|---:|---|
| 1 | Costa Rica | `costa_rica` | San José | 5 | `lists/costa_rica/san_jose.txt` |
| 2 | Panama | `panama` | Panama City | 7 | `lists/panama/panama_city.txt` |
| 3 | Belize | `belize` | Belmopan | 3 | `lists/belize/belmopan.txt` |
| 4 | Nicaragua | `nicaragua` | Managua | 1 | `lists/nicaragua/managua.txt` |
| 5 | Guatemala | `guatemala` | Guatemala City | 0 | `lists/guatemala/guatemala_city.txt` (empty) |
| 6 | El Salvador | `el_salvador` | San Salvador | 0 | `lists/el_salvador/san_salvador.txt` (empty) |
| 7 | Honduras | `honduras` | Tegucigalpa | 0 | `lists/honduras/tegucigalpa.txt` (empty) |

`Central America` as a keyword is not useful. Search country names (not bare
`San Jose`), then filter on country.

## Costa Rica and Panama — only real signals so far

| Country | Search terms | Key institutions / facilities | PRIDE hits | Notes |
|---|---|---|---:|---|
| Costa Rica | "Costa Rica", "Universidad de Costa Rica", UCR | Universidad de Costa Rica; CENAT | 5 / — | Do **not** search bare San Jose. |
| Panama | Panama, "Panama City", "Universidad de Panama", INDICASAT | Universidad de Panamá; INDICASAT | 7 / 0 / — | Accept `Panamá` spelling in affiliations. |

## Belize, Nicaragua, Guatemala, El Salvador, Honduras

| Country | Search terms | PRIDE hits | Notes |
|---|---|---:|---|
| Belize | Belize, Belmopan | 3 / 0 | Small; confirm country. |
| Nicaragua | Nicaragua, Managua | 1 / 0 | Tiny. |
| Guatemala | Guatemala, "Guatemala City" | 0 / 0 | Empty stub. |
| El Salvador | "El Salvador", "San Salvador" | 0 / 0 | Empty stub. |
| Honduras | Honduras, Tegucigalpa | 0 / 0 | Empty stub. |

## Building manifests

```bash
python scripts/build_manifest.py costa_rica san_jose
python scripts/build_manifest.py panama panama_city
python scripts/build_manifest.py belize belmopan
python scripts/build_manifest.py nicaragua managua
python scripts/update_status.py --no-pride --corpus github
```

Keep an accession only when the PRIDE record itself confirms the Central
American country. Refresh `status/plots/central_america.svg` with
`python scripts/update_status.py --no-pride`.
