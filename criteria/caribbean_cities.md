# Caribbean countries for the PXD campaign

Narrative reference for Caribbean cities tracked in `config.yml` with
`region: caribbean`. The region overview is `status/plots/caribbean.svg`
(one horizontal bar per country). Per-country city charts are
`status/plots/<country>.svg` with pages under `status/markdowns/`. Manifests
appear under `lists/<country>/<city>.txt` when scoped; use the same
`build_manifest.py` path (keyword search, then keep only records that confirm
the country).

Scope: Caribbean islands. **Cuba** is the first scoped country (Havana).
Central America (isthmus) and continental North America stay under their own
regions. Suggested order is by likely curated PXD count, not by geography.

**"PRIDE hits"** is `total_records` from the PRIDE Archive v2 full-text search
(`/pride/ws/archive/v2/search/projects?keyword=<term>`), queried 2026-12-02.
After a country filter this region is **very small**.

> **Known traps.** Bare `Cuba` (7) can still include diaspora / sample
> geography — require `countries: [Cuba]`. Prefer `Havana` / `Habana` with the
> same country filter. Same rule as Uppsala: fetch
> `/pride/ws/archive/v2/projects/<PXD>` and require the Caribbean country on
> the record before screening.

## Country list

| Order | Country | Slug | Cities that matter | PRIDE hits (country name) | Manifest |
|---:|---|---|---|---:|---|
| 1 | Cuba | `cuba` | Havana | 7 | `lists/cuba/havana.txt` |

## Cuba

| City | Search terms | Key institutions / facilities | PRIDE hits | Notes |
|---|---|---|---:|---|
| Havana | Cuba, Havana, Habana | CIGB / Cuban biotech when named | 7 / 1 / 0 | Keyword hits exist; **0** survive `countries: [Cuba]` (2026-12-02). Empty stub until a country-confirmed deposit. |

## Building manifests

```bash
python scripts/build_manifest.py cuba havana
python scripts/update_status.py --no-pride --corpus github
```

Keep an accession only when the PRIDE record itself confirms the Caribbean
country. Refresh `status/plots/caribbean.svg` with
`python scripts/update_status.py --no-pride`.
