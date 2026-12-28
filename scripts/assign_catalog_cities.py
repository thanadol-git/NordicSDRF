#!/usr/bin/env python3
"""Split each country's PRIDE catalog remainder (`rest_of_country`) into cities.

`sync_pride_catalog.py` only knows a project's PRIDE *countries*, so every
country-confirmed accession outside the curated city manifests lands in
`lists/<country>/rest_of_country.txt`. This script reads the lab-PI / submitter
affiliations saved by `fetch_pride_catalog.py` (`results/pride_catalog/affiliations.tsv`)
and assigns each of those accessions to a city in that country:

  1. a curated city's `search_terms` from config.yml (so Karolinska/Solna -> Stockholm);
  2. otherwise the GeoNames gazetteer (`geonamescache`, places >= 1000 people) —
     the place name that appears last in an affiliation string wins (addresses end
     "..., <city>, <country>"), larger population breaks ties;
  3. otherwise "City not identified".

Lab-PI affiliations are tried before submitter affiliations. Output:
`results/pride_catalog/city_assignments.tsv` (country, accession, city, city_slug, source).
`update_status.py` uses it to draw one bar per city instead of a "Rest of country" bar.
The `rest_of_country.txt` queue files themselves are not changed.

    python scripts/assign_catalog_cities.py
"""
from __future__ import annotations

import argparse
import csv
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "config.yml"
AFF_TSV = ROOT / "results" / "pride_catalog" / "affiliations.tsv"
OUT_TSV = ROOT / "results" / "pride_catalog" / "city_assignments.tsv"
REST_SLUG = "rest_of_country"
UNKNOWN = "City not identified"
UNKNOWN_SLUG = "city_not_identified"
MIN_POP = 1000

# Campaign slug -> ISO-3166 alpha-2 where the config name doesn't match GeoNames.
ISO_ALIASES = {
    "usa": "US", "united_kingdom": "GB", "south_korea": "KR", "czechia": "CZ",
    "russia": "RU", "drc": "CD", "cote_divoire": "CI", "bosnia_herzegovina": "BA",
    "north_macedonia": "MK", "hong_kong": "HK", "macau": "MO", "taiwan": "TW",
    "vietnam": "VN", "laos": "LA", "iran": "IR", "syria": "SY", "palestine": "PS",
    "brunei": "BN", "moldova": "MD", "tanzania": "TZ", "turkey": "TR", "uae": "AE",
    "eswatini": "SZ", "timor_leste": "TL", "kosovo": "XK", "myanmar": "MM",
    "cape_verde": "CV", "trinidad_and_tobago": "TT", "netherlands": "NL",
}

# Words that are also GeoNames place names but in affiliations are almost never a city.
STOPWORDS = {
    "university", "universite", "universidad", "universidade", "universita", "universitat",
    "institute", "institut", "instituto", "istituto", "center", "centre", "centro",
    "medical", "medicine", "research", "science", "sciences", "department", "school",
    "college", "hospital", "academy", "national", "general", "technology", "biology",
    "health", "life", "clinic", "royal", "union", "faculty", "laboratory", "lab",
    "biochemistry", "chemistry", "physics", "pharmacy", "unit", "group", "division",
    "state", "federal", "central", "north", "south", "east", "west", "new", "city",
    "of", "and", "the", "de", "la", "le", "di", "del", "da", "do", "von", "van",
    "san", "santa", "saint", "st", "mount", "mont", "lake", "river", "park", "hill",
    "core", "facility", "proteomics", "mass", "protein", "cancer", "children", "plant",
    "marine", "agricultural", "agriculture", "veterinary", "biomedical", "molecular",
    "cell", "genetics", "pathology", "nursing", "public", "private", "graduate",
    "company", "inc", "ltd", "gmbh", "corporation", "foundation", "society", "council",
    "ministry", "government", "service", "services", "key", "max", "planck", "pasteur",
    "mayo", "hope", "mission",
    "university hospital", "medical center", "medical school", "research center",
    "independent", "liberty", "progress", "unity", "victory", "justice", "concord",
    "industry", "commerce", "energy", "ocean", "forest", "garden", "valley", "bay",
    "beach", "island", "islands", "port", "harbour", "harbor", "springs", "falls",
    "ciencias", "biologia", "medicina", "salud", "investigacion", "nacional",
    "biologie", "medizin", "klinik", "zentrum", "forschung", "abteilung",
}

_WORD = re.compile(r"[^\W\d_][\w'’\-]*", re.UNICODE)


def fold(text: str) -> str:
    """Casefold and strip accents so 'Göteborg' matches 'Goteborg'."""
    norm = unicodedata.normalize("NFKD", text)
    return "".join(ch for ch in norm if not unicodedata.combining(ch)).casefold().replace("’", "'")


def slugify(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", fold(name)).strip("_") or "city"


def country_iso(slug: str, cdata: dict, by_name: dict[str, str]) -> str | None:
    if slug in ISO_ALIASES:
        return ISO_ALIASES[slug]
    for cand in (cdata.get("name"), slug.replace("_", " ")):
        if cand and fold(cand) in by_name:
            return by_name[fold(cand)]
    return None


# Country is a single city: its own name may stand for the city.
CITY_STATES = {"SG", "MC", "HK", "MO", "LU", "KW", "SM", "VA", "BH", "QA", "DJ", "GI", "LI", "AD", "MT"}

US_STATES = {
    "alabama", "alaska", "arizona", "arkansas", "california", "colorado", "connecticut",
    "delaware", "florida", "georgia", "hawaii", "idaho", "illinois", "indiana", "iowa",
    "kansas", "kentucky", "louisiana", "maine", "maryland", "massachusetts", "michigan",
    "minnesota", "mississippi", "missouri", "montana", "nebraska", "nevada", "new hampshire",
    "new jersey", "new mexico", "new york state", "north carolina", "north dakota", "ohio",
    "oklahoma", "oregon", "pennsylvania", "rhode island", "south carolina", "south dakota",
    "tennessee", "texas", "utah", "vermont", "virginia", "washington state", "west virginia",
    "wisconsin", "wyoming", "washington",
}


def build_gazetteer() -> tuple[dict[str, dict[str, tuple[str, int]]], dict[str, str]]:
    """{ISO: {folded name: (display name, population)}}, {folded country name: ISO}."""
    import geonamescache

    gc = geonamescache.GeonamesCache(min_city_population=MIN_POP)
    by_name = {fold(c["name"]): iso for iso, c in gc.get_countries().items()}
    country_names = set(by_name) | {"usa", "uk", "england", "scotland", "wales", "korea",
                                    "czech republic", "russia", "vietnam", "the netherlands"}
    gaz: dict[str, dict[str, tuple[str, int]]] = defaultdict(dict)
    for city in gc.get_cities().values():
        iso, pop, display = city["countrycode"], int(city.get("population") or 0), city["name"]
        names = {display, *(city.get("alternatenames") or [])}
        for nm in names:
            if not nm or not nm[0].isalpha() or not nm[0].isupper() or len(nm) < 3 or len(nm) > 40:
                continue
            key = fold(nm)
            if key in STOPWORDS or not key.isascii():
                continue
            if key in country_names and iso not in CITY_STATES:
                continue
            if iso == "US" and key in US_STATES and fold(display) != "washington":
                continue
            prev = gaz[iso].get(key)
            if prev is None or pop > prev[1]:
                gaz[iso][key] = (display, pop)
    return gaz, by_name


def ngrams(text: str, max_n: int = 4):
    """(folded n-gram, end offset) for runs of words that start with a capital letter."""
    words = [(m.group(0), m.end()) for m in _WORD.finditer(text)]
    for i, (w, _) in enumerate(words):
        if not w[0].isupper():
            continue
        parts = []
        for j in range(i, min(i + max_n, len(words))):
            parts.append(words[j][0])
            yield fold(" ".join(parts)), words[j][1]


def match_city(affs: list[str], curated: list[tuple[str, str, re.Pattern]],
               gaz: dict[str, tuple[str, int]]) -> tuple[str, str, str] | None:
    """(display name, slug, source) for the first affiliation that names a city."""
    for aff in affs:
        hits = [(m.end(), slug, name) for slug, name, rx in curated for m in rx.finditer(aff)]
        if hits:
            _, slug, name = max(hits)
            return name, slug, f"curated:{slug}"
        best = None
        for key, end in ngrams(aff):
            got = gaz.get(key)
            if got and (best is None or (end, got[1]) > (best[0], best[2])):
                best = (end, got[0], got[1])
        if best:
            return best[1], slugify(best[1]), "gazetteer"
    return None


def load_affiliations() -> dict[str, list[str]]:
    if not AFF_TSV.exists():
        raise SystemExit(f"{AFF_TSV.relative_to(ROOT)} missing — run "
                         "scripts/fetch_pride_catalog.py --affiliations-only first")
    out: dict[str, list[str]] = {}
    for i, ln in enumerate(AFF_TSV.read_text(errors="replace").splitlines()):
        if i == 0 or not ln.strip():
            continue
        acc, *cols = ln.split("\t")
        out[acc] = [a.strip() for col in cols for a in col.split(" | ") if a.strip()]
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--country", action="append", help="limit to these campaign slugs (debug)")
    args = ap.parse_args()

    cfg = yaml.safe_load(CONFIG.read_text())
    gaz, by_name = build_gazetteer()
    affs = load_affiliations()
    rows: list[tuple[str, str, str, str, str]] = []
    summary: Counter = Counter()
    for country, cdata in (cfg.get("countries") or {}).items():
        if args.country and country not in args.country:
            continue
        rest = ROOT / "lists" / country / f"{REST_SLUG}.txt"
        if not rest.exists():
            continue
        ids = [ln.strip() for ln in rest.read_text().splitlines()
               if ln.strip() and not ln.startswith("#")]
        if not ids:
            continue
        iso = country_iso(country, cdata, by_name)
        cgaz = gaz.get(iso, {}) if iso else {}
        curated = []
        for slug, city in (cdata.get("cities") or {}).items():
            terms = city.get("search_terms") or [city.get("name") or slug]
            for t in terms:
                curated.append((slug, city.get("name") or slug,
                                re.compile(rf"(?<!\w){re.escape(t)}(?!\w)", re.IGNORECASE)))
        for acc in ids:
            got = match_city(affs.get(acc, []), curated, cgaz)
            name, slug, source = got if got else (UNKNOWN, UNKNOWN_SLUG, "none")
            rows.append((country, acc, name, slug, source))
            summary[(country, source != "none")] += 1
        if not iso:
            print(f"warning: no ISO code for {country}; only curated terms used")

    OUT_TSV.parent.mkdir(parents=True, exist_ok=True)
    with OUT_TSV.open("w", newline="") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(["country", "accession", "city", "city_slug", "source"])
        w.writerows(sorted(rows))
    hit = sum(v for (c, ok), v in summary.items() if ok)
    print(f"assigned {hit}/{len(rows)} remainder accessions to a city -> {OUT_TSV.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
