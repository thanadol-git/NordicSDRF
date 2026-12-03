# South America countries for the PXD campaign

Narrative reference for South American cities tracked in `config.yml` with
`region: south_america`. The region overview is `status/plots/south_america.svg`
(one horizontal bar per country, same style as Nordic / SEA / South Asia /
Middle East / Central Asia / Oceania / Africa / East Asia). Per-country city
charts are `status/plots/<country>.svg` with pages under `status/markdowns/`.
Manifests appear under `lists/<country>/<city>.txt` when scoped; use the same
`build_manifest.py` path (keyword search, then keep only records that confirm
the country).

Scope: continental South America — Brazil, Argentina, Chile, Colombia, Peru,
Uruguay, Ecuador, Venezuela, Paraguay, Bolivia. **Mexico is North America**
and is **not** included here. Caribbean islands are out of scope for this
region. Suggested order is by likely curated PXD count, not by geography.

**"PRIDE hits"** is `total_records` from the PRIDE Archive v2 full-text search
(`/pride/ws/archive/v2/search/projects?keyword=<term>`), queried 2026-12-02.
The search matches titles, descriptions and affiliation strings, so it both
over-counts (sample geography, demonyms, diaspora, common city names) and
under-counts (submitters who wrote only the institute name). After a country
filter, **Brazil will dominate**; Argentina / Peru / Chile / Colombia are the
next tier; Paraguay and Bolivia currently look empty.

> **Known traps.** Bare `Peru` (176) and `Lima` (160) over-count — many hits
> are not Peruvian labs. Bare `Santiago` (134) collides with other cities /
> names. Prefer institute strings (`USP`, `UNICAMP`, `Fiocruz`, `University of
> Buenos Aires`, `Universidad de Chile`, `Universidad de los Andes`) plus a
> hard `countries` check. `São Paulo` vs `Sao Paulo` both appear; keep both
> spellings in search terms. `South America` / `Latin America` as region
> keywords are not useful (28 / 21). Same rule as Uppsala: fetch
> `/pride/ws/archive/v2/projects/<PXD>` and require the South American country
> in `countries` (or a submitter `country` / affiliation string) before
> screening.

## Country list

| Order | Country | Slug | Cities that matter | PRIDE hits (country name) | Manifest |
|---:|---|---|---|---:|---|
| 1 | Brazil | `brazil` | São Paulo, Rio de Janeiro | 616 | `lists/brazil/<city>.txt` |
| 2 | Peru | `peru` | Lima | 176 | `lists/peru/lima.txt` |
| 3 | Argentina | `argentina` | Buenos Aires | 73 | `lists/argentina/buenos_aires.txt` |
| 4 | Chile | `chile` | Santiago | 34 | `lists/chile/santiago.txt` |
| 5 | Uruguay | `uruguay` | Montevideo | 32 | `lists/uruguay/montevideo.txt` |
| 6 | Colombia | `colombia` | Bogotá | 25 | `lists/colombia/bogota.txt` |
| 7 | Venezuela | `venezuela` | Caracas | 7 | `lists/venezuela/caracas.txt` |
| 8 | Ecuador | `ecuador` | Quito | 2 | `lists/ecuador/quito.txt` |
| 9 | Paraguay | `paraguay` | Asunción | 0 | `lists/paraguay/asuncion.txt` (empty) |
| 10 | Bolivia | `bolivia` | La Paz | 0 | `lists/bolivia/la_paz.txt` (empty stub) |

`South America` / `Latin America` as keywords are not useful. Search city and
institution names, then filter on country.

## Brazil — first (by far the largest)

| City | Search terms | Key institutions / facilities | PRIDE hits | Notes |
|---|---|---|---:|---|
| São Paulo | Brazil, "Sao Paulo", "São Paulo", USP, UNICAMP | USP; UNICAMP; Butantan | 616 / 54 / 145 / — | Start here. Require `countries: [Brazil]`. Include both spellings. |
| Rio de Janeiro | "Rio de Janeiro", Fiocruz, UFRJ | Fiocruz; UFRJ | 73 / — / — | |

Suggested Brazil start order: São Paulo → Rio de Janeiro.

## Argentina, Chile, Colombia, Peru, Uruguay

| Country | Search terms | PRIDE hits | Notes |
|---|---|---:|---|
| Argentina | Argentina, "Buenos Aires", UBA, CONICET | 73 / 34 / — | Prefer institute + country filter. |
| Chile | Chile, Santiago, "Universidad de Chile", "Pontificia Universidad Catolica" | 34 / 134 / — | Bare `Santiago` is noisy — require Chile. |
| Colombia | Colombia, Bogota, Bogotá, "Universidad de los Andes", "Universidad Nacional" | 25 / 2 / — | Accept both Bogotá spellings. |
| Peru | Peru, Lima, Cayetano, "Universidad Peruana" | 176 / 160 / — | High keyword noise — country confirmation is mandatory. |
| Uruguay | Uruguay, Montevideo, UdelaR | 32 / — | |

## Venezuela, Ecuador, Paraguay, Bolivia

| Country | Search terms | PRIDE hits | Notes |
|---|---|---:|---|
| Venezuela | Venezuela, Caracas | 7 / — | Small. |
| Ecuador | Ecuador, Quito | 2 / — | Small. |
| Paraguay | Paraguay, Asuncion, Asunción | 0 / — | Empty stub. |
| Bolivia | Bolivia, "La Paz" | 0 / 12 | Bare `Bolivia` = 0. Bare `La Paz` hits are almost all **Hospital Universitario La Paz (Madrid, Spain)** — drop unless `countries: [Bolivia]`. Empty stub. |

## Building manifests

```bash
python scripts/build_manifest.py brazil sao_paulo
python scripts/build_manifest.py brazil rio_de_janeiro
python scripts/build_manifest.py argentina buenos_aires
python scripts/build_manifest.py chile santiago
python scripts/build_manifest.py colombia bogota
python scripts/update_status.py --no-pride --corpus github
```

Keep an accession only when the PRIDE record itself confirms the South
American country. Refresh `status/plots/south_america.svg` with
`python scripts/update_status.py --no-pride`.
