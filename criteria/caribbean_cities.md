# Caribbean countries for the PXD campaign

Narrative reference for Caribbean cities tracked in `config.yml` with
`region: caribbean`. The region overview is `status/plots/caribbean.svg`
(one horizontal bar per country). Per-country city charts are
`status/plots/<country>.svg` with pages under `status/markdowns/`. Manifests
appear under `lists/<country>/<city>.txt` when scoped; use the same
`build_manifest.py` path (keyword search, then keep only records that confirm
the country). Full-archive leftovers for each country also land in
`lists/<country>/rest_of_country.txt` via `scripts/sync_pride_catalog.py`.

Scope: Caribbean islands. Central America (isthmus) and continental North
America stay under their own regions. Suggested order is by likely curated
PXD count, not by geography.

**"PRIDE hits"** is `total_records` from the PRIDE Archive v2 full-text search
(`/pride/ws/archive/v2/search/projects?keyword=<term>`). After a country
filter this region is **small**.

> **Known traps.** Bare country keywords can include diaspora / sample
> geography — require the Caribbean country on the PRIDE `countries` field
> (or a clear affiliation). Puerto Rico is often tagged `United States` in
> PRIDE; city keyword lists need affiliation confirmation. Same rule as
> Uppsala: fetch `/pride/ws/archive/v2/projects/<PXD>` before screening.

## Country list

| Order | Country | Slug | Cities that matter | Notes |
|---:|---|---|---|---|
| 1 | Cuba | `cuba` | Havana | Empty stub until country-confirmed deposit |
| 2 | Jamaica | `jamaica` | Kingston | UWI / Mona affiliations |
| 3 | Puerto Rico | `puerto_rico` | San Juan | Often `countries: [United States]` |
| 4 | Dominican Republic | `dominican_republic` | Santo Domingo | |
| 5 | Trinidad and Tobago | `trinidad_and_tobago` | Port of Spain | |
| 6 | Barbados | `barbados` | Bridgetown | |
| 7 | Haiti | `haiti` | Port-au-Prince | |

## Building manifests

```bash
python scripts/build_manifest.py jamaica kingston
python scripts/fetch_pride_catalog.py
python scripts/sync_pride_catalog.py
python scripts/update_status.py --no-pride --corpus github
```

Keep an accession only when the PRIDE record itself confirms the Caribbean
country (except Puerto Rico, where affiliation evidence may be required).
Refresh `status/plots/caribbean.svg` with `python scripts/update_status.py --no-pride`.
