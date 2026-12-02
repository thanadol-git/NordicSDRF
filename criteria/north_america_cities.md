# North America countries for the PXD campaign

Narrative reference for North American cities tracked in `config.yml` with
`region: north_america`. The region overview is
`status/plots/north_america.svg` (one horizontal bar per country, same style
as the other campaign regions). Per-country city charts are
`status/plots/<country>.svg` with pages under `status/markdowns/`. Manifests
appear under `lists/<country>/<city>.txt` when scoped; use the same
`build_manifest.py` path (keyword search, then keep only records that confirm
the country).

Scope: continental North America — **United States**, **Canada**, **Mexico** —
plus **Greenland** as a geographic NA stub. Central America stays under
`region: central_america`. Caribbean islands are under `region: caribbean`.
Suggested order is by likely curated PXD count, not by geography.

**Arctic / Antarctica.** Checked 2026-12-02: keyword hits for `Arctic` (38),
`Antarctic` (41), `Antarctica` (20), and `Greenland` (6) are almost entirely
**sample geography** (ice algae, seals, diatoms, ice-sheet microbiomes). Full
PRIDE records typically have `countries: []` and submitter affiliations in
Europe/elsewhere — not polar depositors. There is **no** actionable
`region: arctic` or `region: antarctica` to add: Iceland is already Nordic;
Greenland is kept here as an empty stub until a country-confirmed deposit
appears. Do not build manifests from bare `Arctic` / `Antarctica` keywords.

**"PRIDE hits"** is `total_records` from the PRIDE Archive v2 full-text search
(`/pride/ws/archive/v2/search/projects?keyword=<term>`), queried 2026-12-02.
The search matches titles, descriptions and affiliation strings, so it both
over-counts (common place names, diaspora, sample geography) and under-counts
(institute-only affiliations). After a country filter, **the United States
dominates**; Canada is the next tier; Mexico is smaller; Greenland is empty.

> **Known traps.** Bare `USA` / `United States` (10831 / 9095) is far too
> broad for a city manifest — always search city / institute strings, then
> require `countries: [United States]` (aliases: USA, US, United States of
> America). Bare `Cambridge` (806) mixes UK and US — prefer `Boston` /
> `Broad Institute` / `Harvard Medical`. Bare `Madison` (1678) is name noise —
> do **not** use bare Madison. Bare `UNAM` (233) needs `countries: [Mexico]`.
> Same rule as Uppsala: fetch `/pride/ws/archive/v2/projects/<PXD>` and require
> the North American country in `countries` (or a submitter `country` /
> affiliation string) before screening.

## Country list

| Order | Country | Slug | Cities that matter | PRIDE hits (country name) | Manifest |
|---:|---|---|---|---:|---|
| 1 | United States | `usa` | Boston, Seattle, San Francisco, Stanford, Bethesda, San Diego, New York, Chicago | 9095 | `lists/usa/<city>.txt` |
| 2 | Canada | `canada` | Toronto, Vancouver, Montreal, Ottawa | 1924 | `lists/canada/<city>.txt` |
| 3 | Mexico | `mexico` | Mexico City | 107 | `lists/mexico/mexico_city.txt` |
| 4 | Greenland | `greenland` | Nuuk | 6 | `lists/greenland/nuuk.txt` (empty stub) |

`North America` as a region keyword is not useful. Search city and institution
names, then filter on country.

## United States — first (by far the largest)

| City | Search terms | Key institutions / facilities | PRIDE hits | Notes |
|---|---|---|---:|---|
| Boston | Boston, "Broad Institute", "Harvard Medical" | Broad; Harvard Med; MGH | 925 / — / — | Start here. Require `countries: [United States]`. Avoid bare Cambridge. |
| Seattle | Seattle, "University of Washington", "Institute for Systems Biology" | UW; ISB | 171 / — / — | Prefer full ISB name over bare `ISB`. |
| San Francisco | "San Francisco", UCSF | UCSF | 238 / 118 | |
| Stanford | Stanford | Stanford University | 229 | Separate from SF Bay list. |
| Bethesda | Bethesda, NIH | NIH / NCI campus | 98 / 233 | NIH keyword is noisy — country filter mandatory. |
| San Diego | "San Diego", Scripps | Scripps; UCSD | 205 / 158 | |
| New York | "New York", "Columbia University", "Memorial Sloan" | Columbia; MSKCC | 269 / — / — | Prefer `Columbia University` over bare `Columbia` (UBC false positives). |
| Chicago | Chicago, "University of Chicago", Northwestern | UChicago; Northwestern | 189 / — / — | |

Suggested USA start order: Boston → Seattle → Bethesda → San Francisco →
Stanford → San Diego → New York → Chicago.

## Canada, Mexico, Greenland

| Country | Search terms | PRIDE hits | Notes |
|---|---|---:|---|
| Canada | Canada, Toronto, Vancouver, Montreal, Ottawa, "University of Toronto" | 1924 / 185 / 75 / 102 / 113 | Strong country field (`Canada`). |
| Mexico | Mexico, "Mexico City", UNAM | 107 / 6 / 233 | Prefer Mexico + UNAM with `countries: [Mexico]`. |
| Greenland | Greenland, Nuuk | 6 / 0 | Sample-geography hits so far; empty stub until confirmed. |

## Building manifests

```bash
python scripts/build_manifest.py usa boston
python scripts/build_manifest.py usa seattle
python scripts/build_manifest.py canada toronto
python scripts/build_manifest.py canada vancouver
python scripts/build_manifest.py mexico mexico_city
python scripts/update_status.py --no-pride --corpus github
```

Keep an accession only when the PRIDE record itself confirms the North
American country. Refresh `status/plots/north_america.svg` with
`python scripts/update_status.py --no-pride`.
