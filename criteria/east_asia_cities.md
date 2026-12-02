# East Asia countries for the PXD campaign

Narrative reference for East Asian cities tracked in `config.yml` with
`region: east_asia`. The region overview is `status/plots/east_asia.svg`
(one horizontal bar per country, same style as Nordic / SEA / South Asia /
Middle East / Central Asia / Oceania / Africa). Per-country city charts are
`status/plots/<country>.svg` with pages under `status/markdowns/`. Manifests
appear under `lists/<country>/<city>.txt` when scoped; use the same
`build_manifest.py` path (keyword search, then keep only records that confirm
the country).

Scope: Japan, China, South Korea, Taiwan, Hong Kong, Macau, and Mongolia.
ASEAN members stay under `region: sea`. North Korea currently returns 0 PRIDE
keyword hits and is omitted until a deposit appears. Suggested order is by
likely curated PXD count, not by geography.

**"PRIDE hits"** is `total_records` from the PRIDE Archive v2 full-text search
(`/pride/ws/archive/v2/search/projects?keyword=<term>`), queried 2026-12-02.
The search matches titles, descriptions and affiliation strings, so it both
over-counts (sample geography, demonyms, diaspora, common city names) and
under-counts (submitters who wrote only the institute name). After a country
filter, **China and Japan will dominate**; South Korea / Taiwan / Hong Kong
are the next tier; Macau and Mongolia are small.

> **Known traps.** Bare `China` (5177) and `Japan` (1016) over-count heavily —
> diaspora affiliations, title keywords, and sample geography. Prefer institute
> strings (`Peking University`, `Tsinghua`, `Fudan`, `RIKEN`, `University of
> Tokyo`, `Kyoto University`, `KAIST`, `Academia Sinica`) plus a hard
> `countries` check. Bare `Kyoto` (773) is dominated by Kyoto Encyclopedia /
> KEGG citations — do **not** use bare `Kyoto` as a primary search term; use
> `Kyoto University`. Bare `Korea` overlaps North/South; prefer `South Korea`
> or `Republic of Korea`. `East Asia` as a region keyword is not useful (21).
> Same rule as Uppsala: fetch `/pride/ws/archive/v2/projects/<PXD>` and
> require the East Asian country in `countries` (or a submitter `country` /
> affiliation string) before screening.

## Country list

| Order | Country | Slug | Cities that matter | PRIDE hits (country name) | Manifest |
|---:|---|---|---|---:|---|
| 1 | China | `china` | Beijing, Shanghai, Guangzhou, Shenzhen | 5177 | `lists/china/<city>.txt` |
| 2 | Japan | `japan` | Tokyo, Osaka, Kyoto | 1016 | `lists/japan/<city>.txt` |
| 3 | South Korea | `south_korea` | Seoul | 548 | `lists/south_korea/seoul.txt` |
| 4 | Taiwan | `taiwan` | Taipei | 290 | `lists/taiwan/taipei.txt` |
| 5 | Hong Kong | `hong_kong` | Hong Kong | 239 | `lists/hong_kong/hong_kong.txt` |
| 6 | Macau | `macau` | Macau | 24 | `lists/macau/macau.txt` |
| 7 | Mongolia | `mongolia` | Ulaanbaatar | 26 | `lists/mongolia/ulaanbaatar.txt` |

`East Asia` as a keyword is not useful. Search city and institution names, then
filter on country.

## China — first (largest)

| City | Search terms | Key institutions / facilities | PRIDE hits | Notes |
|---|---|---|---:|---|
| Beijing | Beijing, "Peking University", Tsinghua, CAS | Peking University; Tsinghua; Chinese Academy of Sciences | 642 / — / — / — | Start here. Require `countries: [China]`. |
| Shanghai | Shanghai, Fudan, "Shanghai Jiao Tong" | Fudan; SJTU; CAS Shanghai institutes | 760 / — / — | Bare `Shanghai` still needs the country filter. |
| Guangzhou | Guangzhou, "Sun Yat-sen" | Sun Yat-sen University; SCUT | 246 / — | |
| Shenzhen | Shenzhen, "Southern University of Science" | SUSTech; Shenzhen University | 174 / — | |

Suggested China start order: Beijing → Shanghai → Guangzhou → Shenzhen.

## Japan

| City | Search terms | Key institutions / facilities | PRIDE hits | Notes |
|---|---|---|---:|---|
| Tokyo | Tokyo, "University of Tokyo", RIKEN | University of Tokyo; RIKEN; Tokyo Tech | 279 / — / 44 | Prefer institute strings + `countries: [Japan]`. |
| Osaka | Osaka, "Osaka University" | Osaka University | 113 / — | |
| Kyoto | "Kyoto University" | Kyoto University | — | Do **not** search bare `Kyoto` (KEGG noise). |

## South Korea, Taiwan, Hong Kong, Macau, Mongolia

| Country | Search terms | PRIDE hits | Notes |
|---|---|---:|---|
| South Korea | "South Korea", Seoul, KAIST, Yonsei, "Korea University" | 548 / 227 / — | Prefer `South Korea` / `Republic of Korea` over bare `Korea`. |
| Taiwan | Taiwan, Taipei, "Academia Sinica", "National Taiwan University" | 290 / 94 / — | |
| Hong Kong | "Hong Kong", HKU, "Chinese University of Hong Kong", HKUST | 239 / — | Often listed as its own PRIDE `countries` value. |
| Macau | Macau, Macao, "University of Macau" | 24 / — | Accept `Macao` spelling in country filter. |
| Mongolia | Mongolia, Ulaanbaatar, Ulan-Bator | 26 / — | Central Asia criteria already exclude Mongolia from that region; track it here. **Affiliation `~mongolia` mostly matches Inner Mongolia (China)** — first build kept 18 false positives; manifest cleared to empty until a stricter country/`Ulaanbaatar` filter exists. |

## Building manifests

```bash
python scripts/build_manifest.py china beijing
python scripts/build_manifest.py china shanghai
python scripts/build_manifest.py japan tokyo
python scripts/build_manifest.py south_korea seoul
python scripts/build_manifest.py taiwan taipei
python scripts/update_status.py --no-pride --corpus github
```

Keep an accession only when the PRIDE record itself confirms the East Asian
country / territory. Refresh `status/plots/east_asia.svg` with
`python scripts/update_status.py --no-pride`.
