#!/usr/bin/env python3
"""Refresh the campaign numbers from PRIDE and the working tree.

Reads config.yml, then for every city:
  * pride_hits  - country-confirmed count: keyword-search the city's `search_terms`,
                  then keep only accessions whose PRIDE record confirms the country
                  (same rules as build_manifest.py). Raw keyword accessions still go
                  to results/pride_hits/<country>/<city>.txt; evidence rows update
                  results/<country>/<city>_candidates.tsv. With --no-pride, recount
                  from an existing candidates.tsv when present.
  * pxd_count   - lines in the curated manifest (`pxd_list`, or `lists/<country>/<city>.txt`
                  if that file exists), if the city is scoped
  * in_corpus   - manifest PXDs that already have an SDRF under datasets/ in
                  bigbio/sdrf-annotated-datasets (local sibling checkout by default,
                  or the live GitHub tree with --corpus github); the PXDs are written
                  to results/<country>/<city>_in_corpus.txt so tier 1 can drop them
  * sandbox     - manifest PXDs with an SDRF under sandbox/ in the same community repo
                  (written to results/<country>/<city>_in_sandbox.txt)
  * screened    - data rows in results/<country>/<city>_screen.tsv, if present
  * annotated   - non-blocked manifest PXDs with annotations/<PXD>.sdrf.tsv
                  or split annotations/<PXD>-*.sdrf.tsv artifacts
  * blocked     - manifest PXDs with a local blocker that are not already in
                  sandbox/ or datasets/ (never published upstream as a draft)

and writes the numbers back to config.yml (values only; comments and layout are
preserved), to the README block between <!-- status:begin --> / <!-- status:end -->,
to status/markdowns/<country>.md, to the plain tables in tables/<country>.tsv, and redraws
the per-city bar charts in status/plots/<country>.svg from those tables
(scripts/plot_status.py).

    python scripts/update_status.py              # everything
    python scripts/update_status.py --no-pride   # offline: manifests + annotations;
                                                 # also recounts pride_hits from candidates.tsv
    python scripts/update_status.py --country denmark --dry-run
    python scripts/update_status.py --no-pride --corpus github   # authoritative corpus check
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_manifest import classify, country_display_name, get_json  # noqa: E402
from plot_status import CATEGORIES, write_plots, write_tables  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "config.yml"
README = ROOT / "README.md"
PRIDE_API = "https://www.ebi.ac.uk/pride/ws/archive/v2"
PRIDE_SEARCH = f"{PRIDE_API}/search/projects"
PAGE_SIZE = 100
ACCESSION_RE = re.compile(r"^(PXD|PRD|MSV|RPXD|PAD)\d+$")
MACHINE_KEYS = ("pxd_count", "pride_hits", "in_corpus", "sandbox", "screened", "annotated", "blocked")
CORPUS_REPO = "bigbio/sdrf-annotated-datasets"
GITHUB_TREE = f"https://api.github.com/repos/{CORPUS_REPO}/git/trees/HEAD?recursive=1"
BEGIN, END = "<!-- status:begin -->", "<!-- status:end -->"


# --------------------------------------------------------------------------- PRIDE
def pride_search(term: str, *, retries: int = 3) -> set[str]:
    """All accessions PRIDE's full-text search returns for one keyword."""
    found: set[str] = set()
    page = 0
    while True:
        url = f"{PRIDE_SEARCH}?keyword={urllib.parse.quote(term)}&pageSize={PAGE_SIZE}&page={page}"
        for attempt in range(retries):
            try:
                with urllib.request.urlopen(url, timeout=60) as resp:
                    total = int(resp.headers.get("total_records", "0") or 0)
                    batch = json.loads(resp.read().decode())
                break
            except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
                if attempt == retries - 1:
                    print(f"    ! PRIDE query failed for {term!r}: {exc}", file=sys.stderr)
                    return found
                time.sleep(2 * (attempt + 1))
        found.update(p["accession"] for p in batch if p.get("accession"))
        if len(batch) < PAGE_SIZE or len(found) >= total:
            return found
        page += 1


def candidates_path(country: str, slug: str) -> Path:
    return ROOT / "results" / country / f"{slug}_candidates.tsv"


def load_candidate_rows(country: str, slug: str) -> dict[str, dict[str, str]]:
    """accession -> {verdict, evidence, in_corpus, title} from a prior filter pass."""
    path = candidates_path(country, slug)
    if not path.exists():
        return {}
    with path.open(newline="") as fh:
        return {
            row["accession"]: row
            for row in csv.DictReader(fh, delimiter="\t")
            if row.get("accession")
        }


def confirmed_count_from_candidates(country: str, slug: str) -> int | None:
    """Confirmed (non-legacy) PXD count from candidates.tsv, or None if missing."""
    rows = load_candidate_rows(country, slug)
    if not rows:
        path = candidates_path(country, slug)
        return 0 if path.exists() else None
    return sum(1 for row in rows.values() if row.get("verdict") == "confirmed")


def write_candidate_rows(country: str, slug: str, rows: list[tuple[str, str, str, str, str]]) -> None:
    path = candidates_path(country, slug)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as fh:
        w = csv.writer(fh, delimiter="\t")
        w.writerow(["accession", "verdict", "evidence", "in_corpus", "title"])
        w.writerows(rows)


def country_filter_hits(
    country: str,
    slug: str,
    city: dict,
    cdata: dict,
    accessions: set[str],
    corpus: set[str],
) -> int:
    """Keep only country-confirmed PXDs; reuse/update results/.../_candidates.tsv."""
    display = country_display_name(country, cdata)
    country_terms = list(dict.fromkeys(
        t for c in (cdata.get("cities") or {}).values() for t in (c.get("search_terms") or [])
    )) or list(city.get("search_terms") or [city.get("name", slug)])
    prior = load_candidate_rows(country, slug)
    rows: list[tuple[str, str, str, str, str]] = []
    confirmed = 0
    fetched = 0
    for acc in sorted(accessions):
        cached = prior.get(acc)
        if cached and cached.get("verdict") in {"confirmed", "rejected", "legacy_id"}:
            verdict = cached["verdict"]
            evidence = cached.get("evidence", "")
            title = cached.get("title", "")
            in_corp = "yes" if acc in corpus else (cached.get("in_corpus") or "")
        else:
            rec, _ = get_json(f"{PRIDE_API}/projects/{acc}")
            fetched += 1
            if not rec:
                rows.append((acc, "error", "record fetch failed", "", ""))
                continue
            ok, evidence = classify(rec, country, country_terms, display_name=display)
            legacy = not acc.startswith("PXD")
            verdict = "legacy_id" if legacy and ok else "confirmed" if ok else "rejected"
            title = (rec.get("title") or "")[:100]
            in_corp = "yes" if acc in corpus else ""
        rows.append((acc, verdict, evidence, in_corp, title))
        if verdict == "confirmed":
            confirmed += 1
    write_candidate_rows(country, slug, rows)
    reused = len(accessions) - fetched
    print(f"    country filter: {confirmed} confirmed / {len(accessions)} raw "
          f"(reused {reused}, fetched {fetched})")
    return confirmed


def collect_pride_hits(
    country: str,
    slug: str,
    city: dict,
    cdata: dict,
    out_dir: Path,
    corpus: set[str],
) -> int:
    """Keyword-search PRIDE, write raw hits, return country-confirmed count."""
    union: set[str] = set()
    for term in city.get("search_terms") or [city.get("name", slug)]:
        hits = pride_search(term)
        print(f"    {term!r}: {len(hits)}")
        union |= hits
    out = out_dir / country / f"{slug}.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(sorted(union)) + ("\n" if union else ""))
    if not union:
        write_candidate_rows(country, slug, [])
        return 0
    return country_filter_hits(country, slug, city, cdata, union, corpus)


# --------------------------------------------------------------------------- community corpus
def github_api_headers() -> dict[str, str]:
    """Headers for api.github.com; use GITHUB_TOKEN/GH_TOKEN when set (CI rate limits)."""
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "NordicSDRF-update-status",
    }
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


def _accessions_under(tree_entries: list[dict], top: str) -> set[str]:
    """PXD folder names that contain at least one .sdrf.tsv under top/ (datasets|sandbox)."""
    hits = set()
    for entry in tree_entries:
        parts = entry.get("path", "").split("/")
        if len(parts) >= 3 and parts[0] == top and parts[-1].endswith(".sdrf.tsv"):
            hits.add(parts[1])
    return hits


def github_tree() -> dict | None:
    req = urllib.request.Request(GITHUB_TREE, headers=github_api_headers())
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            tree = json.loads(resp.read().decode())
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        print(f"  ! GitHub tree fetch failed ({exc})", file=sys.stderr)
        return None
    if tree.get("truncated"):
        print("  ! GitHub tree was truncated; corpus check may under-count", file=sys.stderr)
    return tree


def corpus_from_github() -> set[str] | None:
    """PXDs with at least one .sdrf.tsv under datasets/ in the upstream repo."""
    tree = github_tree()
    if tree is None:
        return None
    return _accessions_under(tree.get("tree", []), "datasets")


def sandbox_from_github() -> set[str] | None:
    """PXDs with at least one .sdrf.tsv under sandbox/ in the upstream repo."""
    tree = github_tree()
    if tree is None:
        return None
    return _accessions_under(tree.get("tree", []), "sandbox")


def _local_repo_base(cfg: dict) -> Path:
    return ROOT / cfg.get("tools", {}).get("sdrf_annotated_datasets", "../sdrf-annotated-datasets")


def corpus_from_local(cfg: dict) -> set[str]:
    base = _local_repo_base(cfg) / "datasets"
    if not base.exists():
        print(f"  ! local corpus not found at {base}", file=sys.stderr)
        return set()
    return {d.name for d in base.iterdir() if d.is_dir() and any(d.glob("*.sdrf.tsv"))}


def sandbox_from_local(cfg: dict) -> set[str]:
    base = _local_repo_base(cfg) / "sandbox"
    if not base.exists():
        print(f"  ! local sandbox not found at {base}", file=sys.stderr)
        return set()
    return {d.name for d in base.iterdir() if d.is_dir() and any(d.glob("*.sdrf.tsv"))}


def load_corpus(cfg: dict, source: str) -> tuple[set[str], str]:
    if source == "github":
        hits = corpus_from_github()
        if hits is not None:
            return hits, f"GitHub {CORPUS_REPO}"
        local = corpus_from_local(cfg)
        if local:
            print("  ! falling back to local checkout", file=sys.stderr)
            return local, "local checkout"
        sys.exit(
            "GitHub corpus fetch failed and no local corpus is available "
            "(set GITHUB_TOKEN / GH_TOKEN, or use --corpus local with a sibling checkout)"
        )
    return corpus_from_local(cfg), "local checkout"


def load_sandbox(cfg: dict, source: str) -> tuple[set[str], str]:
    if source == "github":
        hits = sandbox_from_github()
        if hits is not None:
            return hits, f"GitHub {CORPUS_REPO} sandbox/"
        local = sandbox_from_local(cfg)
        if local:
            print("  ! sandbox falling back to local checkout", file=sys.stderr)
            return local, "local checkout sandbox/"
        return set(), "unavailable"
    return sandbox_from_local(cfg), "local checkout sandbox/"


# --------------------------------------------------------------------------- local counts
def conventional_list_relpath(country: str, slug: str) -> str:
    """Geographic city lists live under lists/; affinity PAD lists stay at affinity_pad/."""
    if country == "affinity_pad":
        return f"{country}/{slug}.txt"
    return f"lists/{country}/{slug}.txt"


def humanize_city_slug(slug: str) -> str:
    special = {
        "rest_of_country": "Rest of country",
        "no_country": "No country",
        "other_countries": "Other countries",
    }
    if slug in special:
        return special[slug]
    return slug.replace("_", " ").title()


def augment_cities_from_lists(country: str, cdata: dict) -> None:
    """Attach synthetic city stubs for list files not yet declared in config.yml.

    Lets `sync_pride_catalog.py` write `lists/<country>/rest_of_country.txt` (and
    unmapped buckets) without hand-editing every country block. Synthetic cities
    skip PRIDE keyword search (`pride_search: false`).
    """
    if country == "affinity_pad":
        return
    cities = cdata.setdefault("cities", {})
    lists_dir = ROOT / "lists" / country
    if not lists_dir.is_dir():
        return
    for path in sorted(lists_dir.glob("*.txt")):
        slug = path.stem
        if slug in cities:
            continue
        cities[slug] = {
            "name": humanize_city_slug(slug),
            "pxd_list": str(path.relative_to(ROOT)),
            "pride_search": False,
            "notes": "Auto-discovered from lists/ (catalog sync); not a keyword city",
        }


def manifest_relpath(country: str, slug: str, city: dict | None = None) -> str | None:
    """Config `pxd_list` if set, else `lists/<country>/<city>.txt` when that file exists."""
    seen: list[str] = []
    for path in (city.get("pxd_list") if city else None,
                 conventional_list_relpath(country, slug),
                 f"{country}/{slug}.txt"):
        if path and path not in seen:
            seen.append(path)
            if (ROOT / path).exists():
                return path
    return None


def manifest_ids(country: str, slug: str, city: dict | None = None) -> list[str]:
    """Manifest accessions; chart-only `pxd_ids` / `extra_ids` come from the catalog city split."""
    if city and "pxd_ids" in city:
        ids = list(city["pxd_ids"])
    else:
        path = manifest_relpath(country, slug, city)
        ids = ([ln.strip() for ln in (ROOT / path).read_text().splitlines()
                if ACCESSION_RE.match(ln.strip())] if path else [])
    extra = (city or {}).get("extra_ids")
    if extra:
        have = set(ids)
        ids += [pxd for pxd in extra if pxd not in have]
    return ids


CITY_ASSIGNMENTS = ROOT / "results" / "pride_catalog" / "city_assignments.tsv"
UNKNOWN_CITY = ("city_not_identified", "City not identified")


def split_catalog_remainder(cfg: dict) -> None:
    """Replace each country's `rest_of_country` bucket with one chart row per city.

    Uses `results/pride_catalog/city_assignments.tsv` (scripts/assign_catalog_cities.py).
    Accessions assigned to a curated city join that city's bar (`extra_ids`); others
    get a chart-only city (`pxd_ids`); anything unassigned goes to "City not identified".
    Rows are then ordered by size, "City not identified" last. Charts and tables/ only:
    config.yml, the lists/ queues and status markdown numbers are untouched.
    """
    assigned: dict[str, dict[str, tuple[str, str]]] = {}
    if CITY_ASSIGNMENTS.exists():
        with CITY_ASSIGNMENTS.open(newline="") as fh:
            for row in csv.DictReader(fh, delimiter="\t"):
                assigned.setdefault(row["country"], {})[row["accession"]] = (row["city_slug"], row["city"])
    for country, cdata in cfg["countries"].items():
        cities = cdata.get("cities") or {}
        rest = cities.get("rest_of_country")
        if rest is None:
            continue
        groups: dict[str, tuple[str, list[str]]] = {}
        for pxd in manifest_ids(country, "rest_of_country", rest):
            slug, name = assigned.get(country, {}).get(pxd, UNKNOWN_CITY)
            groups.setdefault(slug, (name, []))[1].append(pxd)
        del cities["rest_of_country"]
        for slug, (name, ids) in groups.items():
            if slug in cities:
                cities[slug]["extra_ids"] = ids
            else:
                cities[slug] = {"name": name, "pxd_ids": ids, "pride_search": False,
                                "notes": "PRIDE catalog remainder, city from affiliations"}
        size = {slug: len(manifest_ids(country, slug, c)) or int(c.get("pride_hits") or 0)
                for slug, c in cities.items()}
        cdata["cities"] = dict(sorted(cities.items(), key=lambda kv: (
            kv[0] == UNKNOWN_CITY[0], -size[kv[0]], kv[1].get("name", kv[0]))))


def screened_count(country: str, slug: str) -> int:
    tsv = ROOT / "results" / country / f"{slug}_screen.tsv"
    if not tsv.exists():
        return 0
    rows = [ln for ln in tsv.read_text().splitlines() if ln.strip()]
    return max(len(rows) - 1, 0)


def blocked_ids() -> set[str]:
    ann = ROOT / "annotations"
    ids = {p.name.split(".")[0] for p in ann.glob("*.BLOCKED.md")}
    summary = ann / "BLOCKED.md"
    if summary.exists():
        ids |= set(re.findall(r"\b(?:PXD|PAD)\d{6}\b", summary.read_text()))
    for tracker in (ROOT / "results").glob("**/*_batch.tsv"):
        with tracker.open(newline="") as fh:
            rows = csv.DictReader(fh, delimiter="\t")
            if not {"accession", "annotation_status"}.issubset(rows.fieldnames or []):
                continue
            ids.update(row["accession"] for row in rows
                       if row["annotation_status"].strip().lower().startswith("blocked"))
    return ids


_LOCAL_ANNOTATED: set[str] | None = None


def local_annotated_ids() -> set[str]:
    """Accessions with annotations/<PXD>.sdrf.tsv or annotations/<PXD>-*.sdrf.tsv."""
    global _LOCAL_ANNOTATED
    if _LOCAL_ANNOTATED is not None:
        return _LOCAL_ANNOTATED
    ann = ROOT / "annotations"
    ids: set[str] = set()
    if ann.is_dir():
        for path in ann.glob("*.sdrf.tsv"):
            stem = path.name[: -len(".sdrf.tsv")]
            base = stem.split("-", 1)[0]
            if ACCESSION_RE.match(base):
                ids.add(base)
    _LOCAL_ANNOTATED = ids
    return ids


def has_local_annotation(pxd: str) -> bool:
    """Return true for either a single SDRF or intentional split artifacts."""
    return pxd in local_annotated_ids()


def local_counts(
    country: str,
    slug: str,
    city: dict,
    blocked: set[str],
    corpus: set[str],
    sandbox: set[str],
) -> dict[str, int]:
    ids = manifest_ids(country, slug, city)
    in_corpus = sorted(pxd for pxd in ids if pxd in corpus)
    in_sandbox = sorted(pxd for pxd in ids if pxd in sandbox)
    # Skip writing huge rest_of_country / unmapped intersection files (catalog scale).
    write_hits = ids and slug not in {"rest_of_country", "no_country", "other_countries"}
    if write_hits:
        out = ROOT / "results" / country / f"{slug}_in_corpus.txt"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text("\n".join(in_corpus) + ("\n" if in_corpus else ""))
        sout = ROOT / "results" / country / f"{slug}_in_sandbox.txt"
        sout.write_text("\n".join(in_sandbox) + ("\n" if in_sandbox else ""))
    # Config "blocked" matches the plot category: local blocker and not upstream.
    annotated = local_annotated_ids()
    unpublished_blocked = sum(pxd in blocked and pxd not in sandbox and pxd not in corpus for pxd in ids)
    return {
        "pxd_count": len(ids),
        "in_corpus": len(in_corpus),
        "sandbox": len(in_sandbox),
        "screened": screened_count(country, slug),
        "annotated": sum(pxd not in blocked and pxd in annotated for pxd in ids),
        "blocked": unpublished_blocked,
    }


def screened_ids(country: str, slug: str) -> set[str]:
    tsv = ROOT / "results" / country / f"{slug}_screen.tsv"
    if not tsv.exists():
        return set()
    return set(re.findall(r"\b(?:PXD|PRD|MSV|RPXD|PAD)\d+\b", tsv.read_text()))


def city_categories(
    country: str,
    slug: str,
    city: dict,
    blocked: set[str],
    corpus: set[str],
    sandbox: set[str],
) -> dict[str, int] | None:
    """Manifest PXDs split into CATEGORIES (plot_status.py), each PXD counted once.

    A PXD that fits several categories goes to the first one in CATEGORIES order
    (annotated > sandbox > blocked > in corpus > screened > to do), so the counts
    add up to the manifest length. *Blocked* is only blockers not already in
    sandbox/ or datasets/. None for a city without a curated manifest.
    """
    if not manifest_relpath(country, slug, city) and "pxd_ids" not in city:
        return None
    screened = screened_ids(country, slug)
    tests = {
        "annotated": lambda p: p not in blocked and has_local_annotation(p),
        "sandbox": lambda p: p in sandbox,
        "blocked": lambda p: p in blocked and p not in sandbox and p not in corpus,
        "in_corpus": lambda p: p in corpus,
        "screened": lambda p: p in screened,
        "todo": lambda p: True,
    }
    counts = {key: 0 for key, *_ in CATEGORIES}
    for pxd in manifest_ids(country, slug, city):
        counts[next(key for key, *_ in CATEGORIES if tests[key](pxd))] += 1
    return counts


# --------------------------------------------------------------------------- writers
def update_config_text(text: str, numbers: dict[tuple[str, str], dict[str, int]], top: dict[str, str],
                       discovered_lists: dict[tuple[str, str], str] | None = None,
                       country_status: dict[str, str] | None = None) -> str:
    """Rewrite machine-owned scalar values in place, keeping comments and order.

    `top` holds top-level bookkeeping keys (pride_hits_queried, corpus_source);
    they are updated if present and inserted just above `countries:` otherwise.
    `discovered_lists` inserts a missing `pxd_list` when `lists/<country>/<city>.txt` exists.
    `country_status` rewrites each country's `status:` from scoped-city progress.
    """
    discovered_lists = discovered_lists or {}
    country_status = country_status or {}
    out, country, city, seen = [], None, None, set()
    key_re = re.compile(r"^(\s*)([A-Za-z_][\w-]*):(.*)$")

    def flush_missing() -> None:
        # machine keys computed for this city but absent from its block: add them after the last one
        extras: list[str] = []
        if country and city and (country, city) in numbers:
            if (country, city) in discovered_lists and "pxd_list" not in seen:
                extras.append(f"{' ' * 8}pxd_list: {discovered_lists[(country, city)]}")
            for key in MACHINE_KEYS:
                if key in numbers[(country, city)] and key not in seen:
                    extras.append(f"{' ' * 8}{key}: {numbers[(country, city)][key]}")
        if extras:
            insert_at = len(out)
            while insert_at and out[insert_at - 1] == "":
                insert_at -= 1
            out[insert_at:insert_at] = extras

    for line in text.splitlines():
        m = key_re.match(line)
        if m:
            indent, key, rest = len(m.group(1)), m.group(2), m.group(3)
            if indent <= 6:
                flush_missing()
                seen = set()
            if indent == 2:
                country, city = key, None
            elif indent == 4 and country and key == "status" and country in country_status:
                line = f"    status: {country_status[country]}"
            elif indent == 6 and country:
                city = key
            elif indent == 8 and key == "pxd_list":
                seen.add("pxd_list")
            elif indent == 8 and country and city and key in MACHINE_KEYS and (country, city) in numbers:
                seen.add(key)
                if key in numbers[(country, city)]:
                    comment = rest.split("#", 1)[1] if "#" in rest else None
                    line = f"{' ' * indent}{key}: {numbers[(country, city)][key]}"
                    if comment is not None:
                        line += f"  #{comment}"
            elif indent == 0 and key in top:
                line = f"{key}: {top[key]}"
        out.append(line)
    flush_missing()
    missing_top = [f"{k}: {v}" for k, v in top.items() if not any(l.startswith(f"{k}:") for l in out)]
    if missing_top:
        insert_at = next((i for i, l in enumerate(out) if l.startswith("countries:")), len(out))
        out[insert_at:insert_at] = [*missing_top, ""]
    return "\n".join(out) + "\n"


def numbers_countries(numbers: dict[tuple[str, str], dict[str, int]]) -> set[str]:
    return {c for c, _ in numbers}


def human_status(status: str) -> str:
    return (status or "not_started").replace("_", " ")


def display_name(country: str, cdata: dict) -> str:
    """`name:` from config.yml (e.g. "Affinity PAD"), else the key title-cased."""
    return cdata.get("name") or country.title()


MARKDOWNS_DIR = "status/markdowns"
MARKDOWNS_LINK = f"[Country status pages]({MARKDOWNS_DIR}/)"


def country_plot(country: str, cdata: dict, plots_dir: str, *, collapsed: bool = False) -> str:
    """Heading + the horizontal bar chart drawn by scripts/plot_status.py.

    When `collapsed` is true (README region sections), wrap in <details> so the
    region overview stays visible and per-country charts stay one click away.
    """
    title = f"{display_name(country, cdata)} — {human_status(cdata.get('status'))}"
    image = f"![{title}: SDRF progress per city]({plots_dir}/{country}.svg)"
    if not collapsed:
        return f"### {title}\n\n{image}"
    # Blank lines inside <details> keep GitHub's markdown image renderer happy.
    return (
        f"<details>\n"
        f"<summary><strong>{title}</strong></summary>\n\n"
        f"{image}\n\n"
        f"</details>"
    )


def catan_plot(plots_dir: str) -> str:
    """Catan-style proteomics board (listed PXD hexes + Nordic co-authorship roads)."""
    return (
        "### Proteomics board (Catan-style)\n\n"
        "Region islands sit on Mercator seats matching `status/plots/world.svg`. Each\n"
        "island draws within-region co-authorship roads (width ∝ shared datasets; same\n"
        "idea as the original Nordic roads). Hex numbers are **listed** PXDs (country\n"
        "proteomics footprint from the city tables), not only local annotations;\n"
        "crowded islands shrink so the world layout holds.\n\n"
        f"![Proteomics board: listed PXDs and Nordic co-authorship roads]"
        f"({plots_dir}/proteomics_catan.svg)\n\n"
        "Interactive Cursor canvas:\n"
        "[`status/canvases/ProteomicsCatanBoard.canvas.tsx`]"
        "(status/canvases/ProteomicsCatanBoard.canvas.tsx)."
    )


def world_plot(plots_dir: str) -> str:
    """All-region stacked bars (full PRIDE catalog coverage after sync)."""
    title = "World — listed PXDs by region"
    return (
        f"### {title}\n\n"
        f"![{title}: SDRF progress by region]({plots_dir}/world.svg)\n\n"
        f"Per-country pages: {MARKDOWNS_LINK}"
    )


def overview_plot(plots_dir: str) -> str:
    """Nordic-country horizontal stacked bars, drawn by plot_status.py."""
    title = "Nordic countries — listed PXDs"
    return (
        f"### {title}\n\n"
        f"![{title}: SDRF progress by country]({plots_dir}/overview.svg)\n\n"
        f"Per-country pages: {MARKDOWNS_LINK}"
    )


def region_status(cfg: dict, region: str) -> str:
    statuses = [d.get("status") or "not_started"
                for d in cfg["countries"].values() if d.get("region") == region]
    if "in_progress" in statuses:
        return "in_progress"
    if "scoped" in statuses:
        return "scoped"
    return "not_started"


def sea_region_status(cfg: dict) -> str:
    return region_status(cfg, "sea")


def region_plot(title: str, svg_name: str, plots_dir: str) -> str:
    """Region overview markdown (horizontal bars) with a link to country pages."""
    return (
        f"### {title}\n\n"
        f"![{title}: SDRF progress by country]({plots_dir}/{svg_name})\n\n"
        f"Per-country pages: {MARKDOWNS_LINK}"
    )


def sea_plot(plots_dir: str) -> str:
    """SEA region overview (horizontal bars), matching the Nordic overview layout."""
    return region_plot("Southeast Asia — listed PXDs", "sea.svg", plots_dir)


def south_asia_plot(plots_dir: str) -> str:
    """South Asia region overview (horizontal bars), matching SEA/Nordic layout."""
    return region_plot("South Asia — listed PXDs", "south_asia.svg", plots_dir)


def middle_east_plot(plots_dir: str) -> str:
    """Middle East region overview (horizontal bars), matching SEA/Nordic layout."""
    return region_plot("Middle East — listed PXDs", "middle_east.svg", plots_dir)


def central_asia_plot(plots_dir: str) -> str:
    """Central Asia region overview (horizontal bars), matching SEA/Nordic layout."""
    return region_plot("Central Asia — listed PXDs", "central_asia.svg", plots_dir)


def oceania_plot(plots_dir: str) -> str:
    """Australia and Oceania region overview (horizontal bars), matching SEA/Nordic layout."""
    return region_plot("Australia and Oceania — listed PXDs", "oceania.svg", plots_dir)


def africa_plot(plots_dir: str) -> str:
    """Africa region overview (horizontal bars), matching SEA/Nordic layout."""
    return region_plot("Africa — listed PXDs", "africa.svg", plots_dir)


def east_asia_plot(plots_dir: str) -> str:
    """East Asia region overview (horizontal bars), matching SEA/Nordic layout."""
    return region_plot("East Asia — listed PXDs", "east_asia.svg", plots_dir)


def south_america_plot(plots_dir: str) -> str:
    """South America region overview (horizontal bars), matching SEA/Nordic layout."""
    return region_plot("South America — listed PXDs", "south_america.svg", plots_dir)


def central_america_plot(plots_dir: str) -> str:
    """Central America region overview (horizontal bars), matching SEA/Nordic layout."""
    return region_plot("Central America — listed PXDs", "central_america.svg", plots_dir)


def north_america_plot(plots_dir: str) -> str:
    """North America region overview (horizontal bars), matching SEA/Nordic layout."""
    return region_plot("North America — listed PXDs", "north_america.svg", plots_dir)


def caribbean_plot(plots_dir: str) -> str:
    """Caribbean region overview (horizontal bars), matching SEA/Nordic layout."""
    return region_plot("Caribbean — listed PXDs", "caribbean.svg", plots_dir)


def europe_plot(plots_dir: str) -> str:
    """Europe region overview (horizontal bars), matching SEA/Nordic layout."""
    return region_plot("Europe — listed PXDs", "europe.svg", plots_dir)


def russia_region_plot(plots_dir: str) -> str:
    """Russia region overview (own region, not Europe). File avoids clashing with russia.svg."""
    return region_plot("Russia — listed PXDs", "russia_region.svg", plots_dir)


def countries_in_region(cfg: dict, region: str) -> list[tuple[str, dict]]:
    return [(c, d) for c, d in cfg["countries"].items() if d.get("region", "nordic") == region]


def unmapped_plot(plots_dir: str) -> str:
    """Catalog leftovers with no/unknown PRIDE country."""
    return region_plot("Unmapped — listed PXDs", "unmapped.svg", plots_dir)


def render_status_block(cfg: dict) -> str:
    queried = cfg.get("pride_hits_queried", "unknown date")
    intro = (f"World + region overviews are shown below. Per-country city charts live in "
             f"{MARKDOWNS_LINK} (and `status/plots/<country>.svg`).\n"
             f"A curated city's bar is its manifest (`lists/<country>/<city>.txt`),\n"
             f"split so every PXD sits in exactly one block: *Local SDRF* (a local file without a\n"
             f"blocker, including files awaiting review), *Sandbox* (an SDRF under `sandbox/` in\n"
             f"[`bigbio/sdrf-annotated-datasets`](https://github.com/{CORPUS_REPO})),\n"
             f"*Blocked* (local or batch-tracker blocker **and** not already in `sandbox/` or\n"
             f"`datasets/` — never published upstream as a draft), *In corpus* (already under\n"
             f"`datasets/`, checked against {cfg.get('corpus_source', 'the local checkout')}),\n"
             f"*Screened*, *To do*.\n"
             f"`lists/<country>/rest_of_country.txt` holds country-confirmed PRIDE catalog\n"
             f"accessions not already in a city keyword manifest (from "
             f"`scripts/fetch_pride_catalog.py` + `scripts/sync_pride_catalog.py`); the charts\n"
             f"split it into one bar per city from PRIDE lab-PI/submitter affiliations\n"
             f"(`scripts/assign_catalog_cities.py`, institution hints in "
             f"`criteria/institution_cities.tsv`), joining a curated city's bar where they match,\n"
             f"with *City not identified* last. "
             f"Unmapped leftovers are `lists/unmapped/`.\n"
             f"A city without a manifest shows a dashed outline sized by its country-confirmed\n"
             f"PRIDE hit count (`search_terms` keyword union, then the same country filter as\n"
             f"`build_manifest.py`, queried {queried}). *Affinity PAD*\n"
             f"is every public dataset in PRIDE's affinity archive, one row per technology\n"
             f"(Olink platforms, SomaScan, NULISA, Other; `affinity_pad/<platform>.txt`, rebuilt by\n"
             f"`python scripts/build_pad_manifest.py`). Regional search terms live in\n"
             f"`criteria/*_cities.md` / `config.yml`.\n"
             f"*To do* is ready for annotation; *Blocked* PXDs need missing metadata before a sandbox or datasets PR.\n"
             f"The numbers behind each chart are in `tables/<country>.tsv`. Regenerate with\n"
             f"`python scripts/update_status.py`; redraw the charts alone from `tables/` with\n"
             f"`python scripts/plot_status.py`.")
    affinity = countries_in_region(cfg, "affinity")
    sea = countries_in_region(cfg, "sea")
    south_asia = countries_in_region(cfg, "south_asia")
    middle_east = countries_in_region(cfg, "middle_east")
    central_asia = countries_in_region(cfg, "central_asia")
    oceania = countries_in_region(cfg, "oceania")
    africa = countries_in_region(cfg, "africa")
    east_asia = countries_in_region(cfg, "east_asia")
    south_america = countries_in_region(cfg, "south_america")
    central_america = countries_in_region(cfg, "central_america")
    caribbean = countries_in_region(cfg, "caribbean")
    north_america = countries_in_region(cfg, "north_america")
    europe = countries_in_region(cfg, "europe")
    russia_region = countries_in_region(cfg, "russia")
    unmapped = countries_in_region(cfg, "unmapped")
    # Per-country charts stay in status/markdowns/ + status/plots/; README only
    # shows Catan + world + region overviews (with a link to those pages).
    parts = [intro, catan_plot("status/plots"), world_plot("status/plots"), overview_plot("status/plots")]
    if sea:
        parts.append(sea_plot("status/plots"))
    if south_asia:
        parts.append(south_asia_plot("status/plots"))
    if middle_east:
        parts.append(middle_east_plot("status/plots"))
    if central_asia:
        parts.append(central_asia_plot("status/plots"))
    if oceania:
        parts.append(oceania_plot("status/plots"))
    if africa:
        parts.append(africa_plot("status/plots"))
    if east_asia:
        parts.append(east_asia_plot("status/plots"))
    if south_america:
        parts.append(south_america_plot("status/plots"))
    if central_america:
        parts.append(central_america_plot("status/plots"))
    if caribbean:
        parts.append(caribbean_plot("status/plots"))
    if north_america:
        parts.append(north_america_plot("status/plots"))
    if europe:
        parts.append(europe_plot("status/plots"))
    if russia_region:
        parts.append(russia_region_plot("status/plots"))
    if unmapped:
        parts.append(unmapped_plot("status/plots"))
    for c, d in affinity:
        # Affinity is a single multi-row chart; keep it open with a link under the image.
        title = f"{display_name(c, d)} — {human_status(d.get('status'))}"
        parts.append(
            f"### {title}\n\n"
            f"![{title}: SDRF progress per city](status/plots/{c}.svg)\n\n"
            f"Page: [{MARKDOWNS_DIR}/{c}.md]({MARKDOWNS_DIR}/{c}.md) · all pages: {MARKDOWNS_LINK}"
        )
    return "\n\n".join(parts)


def update_readme(block: str, dry_run: bool) -> None:
    text = README.read_text()
    if BEGIN not in text or END not in text:
        sys.exit(f"README.md needs {BEGIN} and {END} markers around the status tables")
    head, rest = text.split(BEGIN, 1)
    _, tail = rest.split(END, 1)
    new = f"{head}{BEGIN}\n{block}\n{END}{tail}"
    if not dry_run:
        README.write_text(new)


def write_region_index_page(
    cfg: dict,
    pages_dir: Path,
    *,
    region: str,
    filename: str,
    heading: str,
    plot_md: str,
) -> None:
    countries = countries_in_region(cfg, region)
    if not countries:
        return
    links = "\n".join(
        f"- [{display_name(c, d)}]({c}.md) — {human_status(d.get('status'))}"
        for c, d in countries
    )
    (pages_dir / filename).write_text(
        f"# {heading} — {human_status(region_status(cfg, region))}\n\n"
        f"Generated by `scripts/update_status.py`; PRIDE hits queried "
        f"{cfg.get('pride_hits_queried', 'unknown date')}. "
        f"Region overview below; per-country city charts are linked under it.\n\n"
        f"{plot_md}\n\n"
        f"### Countries\n\n{links}\n"
    )


def write_status_pages(cfg: dict, dry_run: bool) -> None:
    pages_dir = ROOT / "status" / "markdowns"
    if not dry_run:
        pages_dir.mkdir(parents=True, exist_ok=True)
    for country, cdata in cfg["countries"].items():
        page = (f"# {display_name(country, cdata)} — {human_status(cdata.get('status'))}\n\n"
                f"Generated by `scripts/update_status.py`; PRIDE hits queried "
                f"{cfg.get('pride_hits_queried', 'unknown date')}.\n\n"
                f"{country_plot(country, cdata, '../plots')}\n")
        if not dry_run:
            (pages_dir / f"{country}.md").write_text(page)
    if dry_run:
        return
    write_region_index_page(
        cfg, pages_dir, region="sea", filename="sea.md",
        heading="Southeast Asia", plot_md=sea_plot("../plots"),
    )
    write_region_index_page(
        cfg, pages_dir, region="south_asia", filename="south_asia.md",
        heading="South Asia", plot_md=south_asia_plot("../plots"),
    )
    write_region_index_page(
        cfg, pages_dir, region="middle_east", filename="middle_east.md",
        heading="Middle East", plot_md=middle_east_plot("../plots"),
    )
    write_region_index_page(
        cfg, pages_dir, region="central_asia", filename="central_asia.md",
        heading="Central Asia", plot_md=central_asia_plot("../plots"),
    )
    write_region_index_page(
        cfg, pages_dir, region="oceania", filename="oceania.md",
        heading="Australia and Oceania", plot_md=oceania_plot("../plots"),
    )
    write_region_index_page(
        cfg, pages_dir, region="africa", filename="africa.md",
        heading="Africa", plot_md=africa_plot("../plots"),
    )
    write_region_index_page(
        cfg, pages_dir, region="east_asia", filename="east_asia.md",
        heading="East Asia", plot_md=east_asia_plot("../plots"),
    )
    write_region_index_page(
        cfg, pages_dir, region="south_america", filename="south_america.md",
        heading="South America", plot_md=south_america_plot("../plots"),
    )
    write_region_index_page(
        cfg, pages_dir, region="central_america", filename="central_america.md",
        heading="Central America", plot_md=central_america_plot("../plots"),
    )
    write_region_index_page(
        cfg, pages_dir, region="caribbean", filename="caribbean.md",
        heading="Caribbean", plot_md=caribbean_plot("../plots"),
    )
    write_region_index_page(
        cfg, pages_dir, region="north_america", filename="north_america.md",
        heading="North America", plot_md=north_america_plot("../plots"),
    )
    write_region_index_page(
        cfg, pages_dir, region="europe", filename="europe.md",
        heading="Europe", plot_md=europe_plot("../plots"),
    )
    write_region_index_page(
        cfg, pages_dir, region="russia", filename="russia_region.md",
        heading="Russia", plot_md=russia_region_plot("../plots"),
    )
    write_region_index_page(
        cfg, pages_dir, region="unmapped", filename="unmapped.md",
        heading="Unmapped", plot_md=unmapped_plot("../plots"),
    )
    (pages_dir / "world.md").write_text(
        f"# World — listed PXDs by region\n\n"
        f"Generated by `scripts/update_status.py`; PRIDE hits queried "
        f"{cfg.get('pride_hits_queried', 'unknown date')}. "
        f"One bar per campaign region after catalog sync.\n\n"
        f"{world_plot('../plots')}\n"
    )
    write_region_index_page(
        cfg, pages_dir, region="nordic", filename="nordic.md",
        heading="Nordic", plot_md=overview_plot("../plots"),
    )


# --------------------------------------------------------------------------- main
def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--no-pride", action="store_true", help="skip PRIDE queries; keep existing pride_hits")
    ap.add_argument("--country", action="append", help="limit to one or more countries (repeatable)")
    ap.add_argument("--dry-run", action="store_true", help="print the numbers, write nothing")
    ap.add_argument("--hits-dir", default="results/pride_hits", help="where raw PRIDE candidate lists go")
    ap.add_argument("--corpus", choices=["local", "github"], default="local",
                    help="where to check for existing community annotations (default: local sibling checkout)")
    args = ap.parse_args()

    text = CONFIG.read_text()
    cfg = yaml.safe_load(text)
    wanted = set(args.country or cfg["countries"])
    unknown = wanted - set(cfg["countries"])
    if unknown:
        sys.exit(f"unknown countries: {sorted(unknown)}")

    blocked = blocked_ids()
    corpus, corpus_source = load_corpus(cfg, args.corpus)
    sandbox, sandbox_source = load_sandbox(cfg, args.corpus)
    cfg["corpus_source"] = corpus_source
    print(f"community corpus: {len(corpus)} datasets/ PXDs ({corpus_source})")
    print(f"community sandbox: {len(sandbox)} sandbox/ PXDs ({sandbox_source})")
    print(f"local blockers: {len(blocked)}; "
          f"blocked∩sandbox={len(blocked & sandbox)}; "
          f"blocked∩datasets={len(blocked & corpus)}; "
          f"blocked never upstream={len(blocked - sandbox - corpus)}")
    numbers: dict[tuple[str, str], dict[str, int]] = {}
    discovered_lists: dict[tuple[str, str], str] = {}
    country_status: dict[str, str] = {}
    for country, cdata in cfg["countries"].items():
        if country not in wanted:
            continue
        augment_cities_from_lists(country, cdata)
        print(f"{country}:")
        listed = annotated = blocked_n = 0
        for slug, city in (cdata.get("cities") or {}).items():
            n = local_counts(country, slug, city, blocked, corpus, sandbox)
            path = manifest_relpath(country, slug, city)
            if not path:
                n.pop("pxd_count", None)
                n.pop("in_corpus", None)
                n.pop("sandbox", None)
            elif not city.get("pxd_list"):
                discovered_lists[(country, slug)] = path
                city["pxd_list"] = path
            # Catalog leftovers / unmapped buckets skip keyword PRIDE search.
            do_pride = cdata.get("pride_search", True) and city.get("pride_search", True)
            if do_pride:
                if not args.no_pride:
                    print(f"  {city.get('name', slug)} — PRIDE search + country filter")
                    n["pride_hits"] = collect_pride_hits(
                        country, slug, city, cdata, ROOT / args.hits_dir, corpus
                    )
                else:
                    conf = confirmed_count_from_candidates(country, slug)
                    if conf is not None:
                        n["pride_hits"] = conf
            numbers[(country, slug)] = n
            city.update(n)
            listed += n.get("pxd_count") or 0
            annotated += n.get("annotated") or 0
            blocked_n += n.get("blocked") or 0
            print(f"  {city.get('name', slug):<12} " + "  ".join(f"{k}={v}" for k, v in n.items()))
        status = "in_progress" if annotated or blocked_n else "scoped" if listed else "not_started"
        country_status[country] = status
        cdata["status"] = status

    top = {"corpus_source": f"{corpus_source} ({dt.date.today().isoformat()})"}
    if not args.no_pride:
        top["pride_hits_queried"] = dt.date.today().isoformat()
    cfg.update(top)
    new_text = update_config_text(text, numbers, top, discovered_lists, country_status)

    block = render_status_block(cfg)
    if args.dry_run:
        print("\n--- README status block ---\n" + block)
        return
    CONFIG.write_text(new_text)
    update_readme(block, dry_run=False)
    write_status_pages(cfg, dry_run=False)
    split_catalog_remainder(cfg)
    breakdowns = {(country, slug): city_categories(country, slug, city, blocked, corpus, sandbox)
                  for country, cdata in cfg["countries"].items()
                  for slug, city in (cdata.get("cities") or {}).items()}
    write_tables(cfg, breakdowns)
    write_plots()
    print(f"\nupdated {CONFIG.name}, README.md status block, status/markdowns/, tables/, "
          f"status/plots/proteomics_catan.svg + world.svg + region overviews + "
          f"per-country charts"
          + ("" if args.no_pride else f", raw candidate lists in {args.hits_dir}/"))

if __name__ == "__main__":
    main()
