# Europe countries for the PXD campaign

Narrative reference for European cities tracked in `config.yml` with
`region: europe`. The region overview is `status/plots/europe.svg` (one
horizontal bar per country, same style as the other campaign regions).
Per-country city charts are `status/plots/<country>.svg` with pages under
`status/markdowns/`. Manifests appear under `lists/<country>/<city>.txt` when
scoped; use the same `build_manifest.py` path (keyword search, then keep only
records that confirm the country).

Scope: **non-Nordic Europe**. Sweden, Denmark, Norway, Finland, and Iceland
stay under `region: nordic`. Turkey, Cyprus, Israel, and the rest of the
Middle East stay under `region: middle_east`. **Russia is its own region**
(`region: russia`, plot `russia_region.svg`) and is **not** listed here.
Suggested order is by likely curated PXD count, not by geography.

**"PRIDE hits"** is `total_records` from the PRIDE Archive v2 full-text search
(`/pride/ws/archive/v2/search/projects?keyword=<term>`), queried 2026-12-02.
The search matches titles, descriptions and affiliation strings, so it both
over-counts (common place names, sample geography, diaspora) and under-counts
(institute-only affiliations). After a country filter, **Germany and the
United Kingdom dominate**; Switzerland / France / Netherlands / Spain / Italy
are the next tier.

> **Known traps.** Bare `Cambridge` (806) mixes UK and US — prefer
> `University of Cambridge` and require `countries: [United Kingdom]`. Bare
> `Basel` (1253) collides with **basal** biology text — never use bare Basel;
> use `University of Basel`. Bare `Georgia` (128) is the US state — search only
> `Tbilisi`. Bare `Macedonia` is the Greek region / historical usage — search
> `North Macedonia` and `Skopje`. Bare `Germany` / `UK` / `United Kingdom` are far
> too broad for city manifests — search city / institute strings. Same rule as
> Uppsala: fetch `/pride/ws/archive/v2/projects/<PXD>` and require the European
> country in `countries` (or a submitter `country` / affiliation string) before
> screening.

## Country list

| Order | Country | Slug | Cities that matter | PRIDE hits (country name) | Manifest |
|---:|---|---|---|---:|---|
| 1 | Germany | `germany` | Heidelberg, Munich, Berlin | 11202 | `lists/germany/<city>.txt` |
| 2 | United Kingdom | `united_kingdom` | London, Cambridge, Oxford, Edinburgh, Manchester | 3693 | `lists/united_kingdom/<city>.txt` |
| 3 | Switzerland | `switzerland` | Zurich, Geneva, Basel | 2177 | `lists/switzerland/<city>.txt` |
| 4 | France | `france` | Paris, Toulouse, Lyon | 2411 | `lists/france/<city>.txt` |
| 5 | Netherlands | `netherlands` | Amsterdam, Utrecht | 1540 | `lists/netherlands/<city>.txt` |
| 6 | Spain | `spain` | Madrid, Barcelona | 1388 | `lists/spain/<city>.txt` |
| 7 | Italy | `italy` | Milan, Rome | 970 | `lists/italy/<city>.txt` |
| 8 | Austria | `austria` | Vienna | 896 | `lists/austria/vienna.txt` |
| 9 | Belgium | `belgium` | Ghent, Leuven, Brussels | 774 | `lists/belgium/<city>.txt` |
| 10 | Ireland | `ireland` | Dublin | 338 | `lists/ireland/dublin.txt` |
| 11 | Czechia | `czechia` | Prague | 279 / 488 (`Czech Republic`) | `lists/czechia/prague.txt` |
| 12 | Poland | `poland` | Warsaw | 411 | `lists/poland/warsaw.txt` |
| 13 | Portugal | `portugal` | Lisbon | 256 | `lists/portugal/lisbon.txt` |
| 14 | Greece | `greece` | Athens | 135 | `lists/greece/athens.txt` |
| 15 | Hungary | `hungary` | Budapest | 30 | `lists/hungary/budapest.txt` |
| 16 | Romania | `romania` | Bucharest | 37 | `lists/romania/bucharest.txt` |
| 17 | Luxembourg | `luxembourg` | Luxembourg | 73 | `lists/luxembourg/luxembourg.txt` |
| 18 | Estonia | `estonia` | Tallinn | 65 | `lists/estonia/tallinn.txt` |
| 19 | Croatia | `croatia` | Zagreb | 63 | `lists/croatia/zagreb.txt` |
| 20 | Slovakia | `slovakia` | Bratislava | 50 | `lists/slovakia/bratislava.txt` |
| 21 | Slovenia | `slovenia` | Ljubljana | 34 | `lists/slovenia/ljubljana.txt` |
| 22 | Latvia | `latvia` | Riga | 28 | `lists/latvia/riga.txt` |
| 23 | Bulgaria | `bulgaria` | Sofia | 3 / 24 (`Sofia`) | `lists/bulgaria/sofia.txt` |
| 24 | Monaco | `monaco` | Monaco | 20 | `lists/monaco/monaco.txt` |
| 25 | Serbia | `serbia` | Belgrade | 19 | `lists/serbia/belgrade.txt` |
| 26 | Malta | `malta` | Valletta | 14 | `lists/malta/valletta.txt` |
| 27 | Lithuania | `lithuania` | Vilnius | 11 | `lists/lithuania/vilnius.txt` |
| 28 | Azerbaijan | `azerbaijan` | Baku | 0 / 10 (`Baku`) | `lists/azerbaijan/baku.txt` |
| 29 | Montenegro | `montenegro` | Podgorica | 9 | `lists/montenegro/podgorica.txt` |
| 30 | Armenia | `armenia` | Yerevan | 6 | `lists/armenia/yerevan.txt` |
| 31 | North Macedonia | `north_macedonia` | Skopje | 5 | `lists/north_macedonia/skopje.txt` |
| 32 | Moldova | `moldova` | Chisinau | 5 | `lists/moldova/chisinau.txt` |
| 33 | Liechtenstein | `liechtenstein` | Vaduz | 2 | `lists/liechtenstein/vaduz.txt` |
| 34 | Ukraine | `ukraine` | Kyiv | 1 | `lists/ukraine/kyiv.txt` |
| 35 | Kosovo | `kosovo` | Pristina | 0 / 2 (`Pristina`) | `lists/kosovo/pristina.txt` |
| 36 | Belarus | `belarus` | Minsk | 0 / 2 (`Minsk`) | `lists/belarus/minsk.txt` |
| 37 | Bosnia and Herzegovina | `bosnia_herzegovina` | Sarajevo | 1 | `lists/bosnia_herzegovina/sarajevo.txt` |
| 38 | Georgia | `georgia` | Tbilisi | 128 (`Georgia`) / 0 (`Tbilisi`) | `lists/georgia/tbilisi.txt` |
| 39 | Albania | `albania` | Tirana | 0 | `lists/albania/tirana.txt` |
| 40 | Andorra | `andorra` | Andorra la Vella | 0 | `lists/andorra/andorra_la_vella.txt` |
| 41 | San Marino | `san_marino` | San Marino | 0 | `lists/san_marino/san_marino.txt` |

Keyword counts above are unfiltered (queried 2026-12-02). After `build_manifest.py` the country filter usually drops most of them.

## Germany / United Kingdom / Switzerland — largest

| Country | Search terms | PRIDE hits | Notes |
|---|---|---:|---|
| Germany | Heidelberg, Munich, Berlin, EMBL | 479 / 822 / 560 / 173 | Require `countries: [Germany]`. |
| United Kingdom | London, "University of Cambridge", "University of Oxford", Edinburgh, Manchester, "Francis Crick" | 1968 / 251 / 320 / 259 / 433 / 192 | Avoid bare Cambridge. PRIDE country is `United Kingdom`. |
| Switzerland | Zurich, "ETH Zurich", Geneva, "University of Basel" | 537 / 287 / 210 / 84 | **Never** bare `Basel` (basal noise). |

## France, Netherlands, Spain, Italy, Austria, Belgium

| Country | Search terms | PRIDE hits | Notes |
|---|---|---:|---|
| France | Paris, Toulouse, Lyon | 480 / 117 / 114 | |
| Netherlands | Amsterdam, Utrecht | 405 / 301 | Utrecht is the known Uppsala false-positive source. |
| Spain | Madrid, Barcelona | 297 / 223 | |
| Italy | Milan, Rome | 227 / 215 | |
| Austria | Vienna | 697 | |
| Belgium | Ghent, Leuven, "KU Leuven", Brussels | 253 / 97 / 68 / 37 | |

## Ireland, Czechia, Poland, Portugal, Greece, Hungary, Romania

| Country | Search terms | PRIDE hits | Notes |
|---|---|---:|---|
| Ireland | Dublin, Ireland | 350 / 338 | |
| Czechia | Prague, Czechia, "Czech Republic" | 131 / 279 / 488 | Accept both country spellings in the filter. |
| Poland | Warsaw, Poland | 145 / 411 | |
| Portugal | Lisbon, Portugal | 29 / 256 | |
| Greece | Athens, Greece | 112 / 135 | |
| Hungary | Budapest, Hungary | 9 / 30 | Small. |
| Romania | Bucharest, Romania | 11 / 37 | Small. |

Russia is tracked under `region: russia` (see `config.yml` / `lists/russia/moscow.txt`).

## Baltics, Visegrad leftover, Balkans

| Country | Search terms | PRIDE hits | Notes |
|---|---|---:|---|
| Estonia | Estonia, Tallinn | 65 / 7 | |
| Latvia | Latvia, Riga | 7 / 28 | |
| Lithuania | Lithuania, Vilnius | 11 / 5 | |
| Slovakia | Slovakia, Bratislava | 50 / 7 | |
| Croatia | Croatia, Zagreb | 63 / 61 | |
| Slovenia | Slovenia, Ljubljana | 34 / 23 | |
| Bulgaria | Bulgaria, Sofia | 3 / 24 | `Sofia` is also a given name — require `countries: [Bulgaria]`. |
| Serbia | Serbia, Belgrade | 19 / 18 | |
| North Macedonia | "North Macedonia", Skopje | 5 / 6 | **Never** bare `Macedonia`. |
| Montenegro | Montenegro, Podgorica | 9 / 0 | |
| Albania | Albania, Tirana | 0 / 0 | Empty stub. |
| Bosnia and Herzegovina | Bosnia, Sarajevo | 1 / 0 | |
| Kosovo | Kosovo, Pristina | 0 / 2 | |
| Malta | Malta, Valletta | 14 / 2 | |

## East Europe, Caucasus, microstates

| Country | Search terms | PRIDE hits | Notes |
|---|---|---:|---|
| Ukraine | Ukraine, Kyiv, Kiev | 1 / 0 / 2 | |
| Belarus | Belarus, Minsk | 0 / 2 | |
| Moldova | Moldova, Chisinau | 5 / 0 | |
| Luxembourg | Luxembourg | 73 | Country and city share the name. |
| Monaco | Monaco | 20 | |
| Liechtenstein | Liechtenstein, Vaduz | 2 / 0 | |
| Andorra | Andorra | 0 | Empty stub. |
| San Marino | "San Marino" | 0 | Empty stub. |
| Georgia | Tbilisi | 0 | **Never** search bare `Georgia` (US state / University of Georgia). Affiliation matcher also drops bare `Georgia`. |
| Armenia | Armenia, Yerevan | 6 / 0 | |
| Azerbaijan | Azerbaijan, Baku | 0 / 10 | |

## Building manifests

```bash
python scripts/build_manifest.py germany heidelberg
python scripts/build_manifest.py united_kingdom london
python scripts/build_manifest.py switzerland zurich
python scripts/build_manifest.py france paris
python scripts/build_manifest.py netherlands amsterdam
python scripts/build_manifest.py estonia tallinn
python scripts/build_manifest.py croatia zagreb
python scripts/build_manifest.py georgia tbilisi
python scripts/update_status.py --no-pride --corpus github
```

Keep an accession only when the PRIDE record itself confirms the European
country. Refresh `status/plots/europe.svg` with
`python scripts/update_status.py --no-pride`.
