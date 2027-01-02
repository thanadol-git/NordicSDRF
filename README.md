# NordicSDRF

Annotate every Nordic-affiliated PRIDE proteomics dataset with a validated
[SDRF](https://github.com/bigbio/proteomics-metadata-standard) file, worked
country by country and city by city, starting with Sweden.

This repo is a **campaign tracker**, not an annotation engine. The actual
annotation work is done by [`sdrf-skills`](https://github.com/bigbio/sdrf-skills)
(the skill pack you've used before — `sdrf-metascreen`, `sdrf-annotate`,
`sdrf-validate`, `sdrf-fix`, `sdrf-review`, `sdrf-adversarial-review`, ...).
NordicSDRF holds the city manifests, the screening/annotation outputs, and the
progress tracker; finished SDRFs eventually get contributed upstream to
[`sdrf-annotated-datasets`](https://github.com/bigbio/sdrf-annotated-datasets)
via `sdrf-contribute`.

Annotation is three tiers, cheapest first: local GPU (dedup / triage) → Codex
(`sdrf-metascreen`) → Claude (`sdrf-annotate` + review). Setup, Ollama, Slurm,
and how to watch a run are in [`docs/workflow.md`](docs/workflow.md).

## Starting a Claude session

For each annotation batch, start the session with these three repos attached:

* `thanadol-git/NordicSDRF`
* `thanadol-git/sdrf-skills`
* `bigbio/sdrf-annotated-datasets`

Do **not** also attach the fork `thanadol-git/sdrf-annotated-datasets`: it has
the same name as the BigBio repo, so the two can't share a session, and BigBio
then can't be attached. With BigBio attached, Claude can push the branch and
open the BigBio PR itself through the GitHub REST API (`gh pr create` does not
work in Claude Code sessions).

## Repository layout

```
NordicSDRF/
├── config.yml          # countries → cities → counts/status
├── lists/              # curated PXD manifests (lists/<country>/<city>.txt)
├── affinity_pad/       # PRIDE affinity-archive PAD lists
├── annotations/        # local SDRFs, reports, BLOCKED.md
├── results/            # screens, candidates, logs (gitignored traces)
├── tables/             # machine tables for plots
├── status/             # markdowns/ + plots/ (generated)
├── criteria/           # city inventories + screen rules
├── docs/workflow.md
└── scripts/            # build_manifest, update_status, plots, annotate helpers
```

`sdrf-skills` is used as an external dependency, not vendored — either a
sibling checkout (`../sdrf-skills`, already present on this machine, and the
default recorded in `config.yml`) or a git submodule if you want the repo
self-contained and pinned to a version.

`config.yml` is the single manifest: which sibling tools to use, the
tier-1/2/3 pipeline assignment, and per-country/per-city search terms, PXD
counts and progress counters. The numeric fields are machine-written by
`scripts/update_status.py`, which also regenerates the charts below,
`status/markdowns/<country>.md`, `tables/`, and `status/plots/`. Edit names, search
terms and notes by hand. A city is scoped as soon as `lists/<country>/<city>.txt`
exists — you do not need to add `pxd_list` in `config.yml` first.

## Current status

Charts below are generated. To check a live annotation run, read a JSONL
trace, or refresh the numbers from files on this machine (no tokens), see
[Checking status locally](docs/workflow.md#checking-status-locally).

<!-- status:begin -->
World + region overviews are shown below. Per-country city charts live in [Country status pages](status/markdowns/) (and `status/plots/<country>.svg`).
A curated city's bar is its manifest (`lists/<country>/<city>.txt`),
split so every PXD sits in exactly one block: *Local SDRF* (a local file without a
blocker, including files awaiting review), *Sandbox* (an SDRF under `sandbox/` in
[`bigbio/sdrf-annotated-datasets`](https://github.com/bigbio/sdrf-annotated-datasets)),
*Blocked* (local or batch-tracker blocker **and** not already in `sandbox/` or
`datasets/` — never published upstream as a draft), *In corpus* (already under
`datasets/`, checked against GitHub bigbio/sdrf-annotated-datasets (2027-01-02)),
*Screened*, *To do*.
`lists/<country>/rest_of_country.txt` holds country-confirmed PRIDE catalog
accessions not already in a city keyword manifest (from `scripts/fetch_pride_catalog.py` + `scripts/sync_pride_catalog.py`); the charts
split it into one bar per city from PRIDE lab-PI/submitter affiliations
(`scripts/assign_catalog_cities.py`, institution hints in `criteria/institution_cities.tsv`), joining a curated city's bar where they match,
with *City not identified* last. Unmapped leftovers are `lists/unmapped/`.
A city without a manifest shows a dashed outline sized by its country-confirmed
PRIDE hit count (`search_terms` keyword union, then the same country filter as
`build_manifest.py`, queried 2027-01-02). *Affinity PAD*
is every public dataset in PRIDE's affinity archive, one row per technology
(Olink platforms, SomaScan, NULISA, Other; `affinity_pad/<platform>.txt`, rebuilt by
`python scripts/build_pad_manifest.py`). Regional search terms live in
`criteria/*_cities.md` / `config.yml`.
*To do* is ready for annotation; *Blocked* PXDs need missing metadata before a sandbox or datasets PR.
The numbers behind each chart are in `tables/<country>.tsv`. Regenerate with
`python scripts/update_status.py`; redraw the charts alone from `tables/` with
`python scripts/plot_status.py`.

### Proteomics board (Catan-style)

Region islands sit on Mercator seats matching `status/plots/world.svg`. Each
island draws within-region co-authorship roads (width ∝ shared datasets; same
idea as the original Nordic roads). Hex numbers are **listed** PXDs (country
proteomics footprint from the city tables), not only local annotations;
crowded islands shrink so the world layout holds.

![Proteomics board: listed PXDs and Nordic co-authorship roads](status/plots/proteomics_catan.svg)

Interactive Cursor canvas:
[`status/canvases/ProteomicsCatanBoard.canvas.tsx`](status/canvases/ProteomicsCatanBoard.canvas.tsx).

### World — listed PXDs by region

![World — listed PXDs by region: SDRF progress by region](status/plots/world.svg)

Per-country pages: [Country status pages](status/markdowns/)

### Nordic countries — listed PXDs

![Nordic countries — listed PXDs: SDRF progress by country](status/plots/overview.svg)

Per-country pages: [Country status pages](status/markdowns/)

### Southeast Asia — listed PXDs

![Southeast Asia — listed PXDs: SDRF progress by country](status/plots/sea.svg)

Per-country pages: [Country status pages](status/markdowns/)

### South Asia — listed PXDs

![South Asia — listed PXDs: SDRF progress by country](status/plots/south_asia.svg)

Per-country pages: [Country status pages](status/markdowns/)

### Middle East — listed PXDs

![Middle East — listed PXDs: SDRF progress by country](status/plots/middle_east.svg)

Per-country pages: [Country status pages](status/markdowns/)

### Central Asia — listed PXDs

![Central Asia — listed PXDs: SDRF progress by country](status/plots/central_asia.svg)

Per-country pages: [Country status pages](status/markdowns/)

### Australia and Oceania — listed PXDs

![Australia and Oceania — listed PXDs: SDRF progress by country](status/plots/oceania.svg)

Per-country pages: [Country status pages](status/markdowns/)

### Africa — listed PXDs

![Africa — listed PXDs: SDRF progress by country](status/plots/africa.svg)

Per-country pages: [Country status pages](status/markdowns/)

### East Asia — listed PXDs

![East Asia — listed PXDs: SDRF progress by country](status/plots/east_asia.svg)

Per-country pages: [Country status pages](status/markdowns/)

### South America — listed PXDs

![South America — listed PXDs: SDRF progress by country](status/plots/south_america.svg)

Per-country pages: [Country status pages](status/markdowns/)

### Central America — listed PXDs

![Central America — listed PXDs: SDRF progress by country](status/plots/central_america.svg)

Per-country pages: [Country status pages](status/markdowns/)

### Caribbean — listed PXDs

![Caribbean — listed PXDs: SDRF progress by country](status/plots/caribbean.svg)

Per-country pages: [Country status pages](status/markdowns/)

### North America — listed PXDs

![North America — listed PXDs: SDRF progress by country](status/plots/north_america.svg)

Per-country pages: [Country status pages](status/markdowns/)

### Europe — listed PXDs

![Europe — listed PXDs: SDRF progress by country](status/plots/europe.svg)

Per-country pages: [Country status pages](status/markdowns/)

### Russia — listed PXDs

![Russia — listed PXDs: SDRF progress by country](status/plots/russia_region.svg)

Per-country pages: [Country status pages](status/markdowns/)

### Unmapped — listed PXDs

![Unmapped — listed PXDs: SDRF progress by country](status/plots/unmapped.svg)

Per-country pages: [Country status pages](status/markdowns/)

### Affinity PAD — in progress

![Affinity PAD — in progress: SDRF progress per city](status/plots/affinity_pad.svg)

Page: [status/markdowns/affinity_pad.md](status/markdowns/affinity_pad.md) · all pages: [Country status pages](status/markdowns/)
<!-- status:end -->

No duplicates found within or across the four Swedish city lists. Two
anomalies to resolve before screening:

- `lists/sweden/stockholm.txt` line 1 is `PRD000423`, an old pre-`PXD`
  ProteomeXchange accession that ProteomeCentral rejects outright — resolve it
  to its current `PXD` id or drop it.
- `lists/sweden/uppsala.txt` contains Utrecht false positives `PXD001817`,
  `PXD004529`, and `PXD007189`: their PI addresses contain *Uppsalalaan 8,
  Utrecht* and PRIDE records `countries: [Netherlands]`. Keyword-built
  manifests will contain more of these; tier 1 should require a Nordic country
  in the PRIDE record's `countries` / affiliation fields before an accession
  goes to screening.

## Authorship network

Who publishes the datasets in the manifests, and which labs share people. Every
curated accession (`lists/` + `affinity_pad/`) is pulled from PRIDE; people are its
submitters, lab PIs and the authors of its linked publication, matched on surname +
initials. Two people are linked when they share at least two datasets. The chart is
**Nordic-first**: Nordic authors on ≥ `--min-datasets` datasets, plus a thin muted
ring of non-Nordic co-authors (higher threshold, capped). Dark links cross a Nordic
border; faint bridges reach outside. Hover a node for its datasets, city and affiliation.

![Authorship network of curated PRIDE datasets](status/plots/authorship.svg)

The data behind the chart is in `tables/authorship_people.tsv` (everyone on ≥ 2
datasets, with their accessions) and `tables/authorship_edges.tsv`. Name matching is
heuristic: two different "Hansen J" collapse into one node, and one person publishing
under two sets of initials can stay split.

```bash
python scripts/plot_authorship.py                     # fetch new PRIDE records, rebuild tables + SVG
python scripts/plot_authorship.py --plot-only         # redraw from tables/
python scripts/plot_authorship.py --min-datasets 10   # sparser Nordic core
python scripts/plot_authorship.py --max-other 0       # Nordic-only
```

## Nordic cities

`criteria/nordic_cities.md` scopes the whole campaign: for each of the five
countries it lists the cities, the institutions and core facilities behind
them, the search terms that find them in PRIDE (English spellings first —
diacritic forms return almost nothing), a rough PRIDE full-text hit count per
city (queried 2026-09-23), and the known false-positive traps. The candidate
cities are also recorded per country in `config.yml` as `candidate_cities`.

| Country | Cities that matter | PRIDE hits (country) | Status |
|---|---|---:|---|
| Sweden | Stockholm, Uppsala, Gothenburg, Lund (+ Umeå, Linköping, Örebro, small) | 1149 | in progress |
| Denmark | Copenhagen (CPR, Rigshospitalet), Odense (SDU), Aarhus, Aalborg, Lyngby (DTU), Roskilde | 1600 | in progress (Roskilde) |
| Norway | Bergen (PROBE), Oslo (OUS), Trondheim (NTNU/PROMEC), Ås (NMBU), Tromsø, Stavanger | 461 | not started |
| Finland | Helsinki/Espoo, Turku, Oulu, Tampere, Kuopio, Jyväskylä | 205 | in progress |
| Iceland | Reykjavík (mostly affinity proteomics, little in PRIDE) | 6 | in progress |

Suggested order after Sweden: Denmark, Norway, Finland, Iceland. To scope a
city, run the tier-1 manifest builder — PRIDE has no working country filter,
so it unions the city's `search_terms` from `config.yml`, fetches every
candidate record and keeps an accession only when the record itself confirms
the country (`countries`, a submitter's `country`, or a city/institution term
in an affiliation string):

```bash
python scripts/build_manifest.py denmark roskilde --dry-run       # see the evidence first
python scripts/build_manifest.py denmark roskilde                 # writes lists/denmark/roskilde.txt + results/denmark/roskilde_candidates.tsv
python scripts/update_status.py --no-pride --corpus github        # picks up the new .txt, redraws README charts
```

Iceland was scoped this way: 65 keyword candidates → 3 confirmed PXDs (all
Rolfsson lab, University of Iceland) + 1 legacy `PRD` id; 61 rejected, e.g.
"deCODE" matching *decode*, and a Norwegian dataset that cites Iceland. The
same run on `lists/sweden/uppsala.txt` would have rejected the Utrecht dataset.

Daily queue, local GPU annotation, Slurm, and the review gate:
[`docs/workflow.md`](docs/workflow.md).

```bash
python scripts/daily_queue.py iceland
python scripts/update_status.py --no-pride --corpus github
```

## Next steps

1. Resolve `PRD000423` in the Stockholm list.
2. Write `criteria/nordic_screen.md` (Swedish institution/city affiliation,
   MS-based proteomics scope, any exclusions you want — e.g. non-human only).
3. Write `scripts/check_existing_coverage.py` and `scripts/local_triage.py`
   (tier 1 automation in [`docs/workflow.md`](docs/workflow.md)).
4. Run Stockholm end-to-end first as a pilot to tune `dig_passes` and the
   local triage model choice before scaling to the other three cities.
