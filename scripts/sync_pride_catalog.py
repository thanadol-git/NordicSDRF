#!/usr/bin/env python3
"""Assign every PRIDE catalog accession into campaign lists/.

Reads `results/pride_catalog/projects.tsv` (from fetch_pride_catalog.py) and:

  1. Maps PRIDE `countries` strings onto config.yml country slugs.
  2. For each mapped country, writes `lists/<country>/rest_of_country.txt` with
     accessions that are in the catalog for that country but not already in any
     other city manifest under `lists/<country>/`.
  3. Writes leftovers to `lists/unmapped/no_country.txt` (empty/missing country)
     and `lists/unmapped/other_countries.txt` (PRIDE country not in the campaign).
  4. Writes a coverage summary to `results/pride_catalog/coverage.tsv`.

City keyword manifests stay the curated queues; `rest_of_country` is the
country-confirmed remainder so the tracker can include the full PRIDE archive.

    python scripts/sync_pride_catalog.py
    python scripts/sync_pride_catalog.py --dry-run
"""
from __future__ import annotations

import argparse
import csv
from collections import Counter, defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "results" / "pride_catalog" / "projects.tsv"
COVERAGE = ROOT / "results" / "pride_catalog" / "coverage.tsv"
LISTS = ROOT / "lists"
REST_SLUG = "rest_of_country"
UNMAPPED = "unmapped"

# Extra PRIDE spellings → campaign slug (beyond config display names).
PRIDE_ALIASES: dict[str, str] = {
    "united states": "usa",
    "united states of america": "usa",
    "usa": "usa",
    "u.s.a.": "usa",
    "u.s.": "usa",
    "uk": "united_kingdom",
    "u.k.": "united_kingdom",
    "great britain": "united_kingdom",
    "england": "united_kingdom",
    "scotland": "united_kingdom",
    "wales": "united_kingdom",
    "czech republic": "czechia",
    "czechia": "czechia",
    "korea": "south_korea",
    "republic of korea": "south_korea",
    "south korea": "south_korea",
    "viet nam": "vietnam",
    "russian federation": "russia",
    "türkiye": "turkey",
    "turkiye": "turkey",
    "palestine, state of": "palestine",
    "state of palestine": "palestine",
    "brunei darussalam": "brunei",
    "syria": "syria",
    "syrian arab republic": "syria",
    "iran, islamic republic of": "iran",
    "iran (islamic republic of)": "iran",
    "moldova, republic of": "moldova",
    "republic of moldova": "moldova",
    "tanzania, united republic of": "tanzania",
    "united republic of tanzania": "tanzania",
    "congo, the democratic republic of the": "drc",
    "democratic republic of the congo": "drc",
    "congo (democratic republic)": "drc",
    "laos": "laos",
    "lao people's democratic republic": "laos",
    "macao": "macau",
    "macau sar": "macau",
    "hong kong sar": "hong_kong",
    "taiwan, province of china": "taiwan",
    "cote d'ivoire": "cote_divoire",
    "côte d'ivoire": "cote_divoire",
    "ivory coast": "cote_divoire",
    "bosnia and herzegovina": "bosnia_herzegovina",
    "north macedonia": "north_macedonia",
    "macedonia": "north_macedonia",
    "the netherlands": "netherlands",
    "holland": "netherlands",
    "people's republic of china": "china",
    "prc": "china",

    "jamaica": "jamaica",
    "puerto rico": "puerto_rico",
    "dominican republic": "dominican_republic",
    "trinidad and tobago": "trinidad_and_tobago",
    "barbados": "barbados",
    "haiti": "haiti",
    "macau sar china": "macau",
    "guadeloupe": "france",  # overseas department; keep with France
    "american samoa": "usa",
    "christmas island": "australia",
    "montserrat": "united_kingdom",
}



def build_pride_to_slug(cfg: dict) -> dict[str, str]:
    """Lowercased PRIDE country string → campaign slug."""
    mapping: dict[str, str] = dict(PRIDE_ALIASES)
    for slug, cdata in (cfg.get("countries") or {}).items():
        if slug in (UNMAPPED, "affinity_pad"):
            continue
        name = (cdata.get("name") or slug.replace("_", " ")).strip()
        mapping[name.lower()] = slug
        mapping[slug.replace("_", " ").lower()] = slug
        mapping[slug.lower()] = slug
    return mapping


def read_catalog(path: Path) -> list[tuple[str, list[str]]]:
    """Parse accession\\tcountries\\ttitle lines (title may be truncated; no CSV quoting)."""
    rows: list[tuple[str, list[str]]] = []
    for i, ln in enumerate(path.read_text(errors="replace").splitlines()):
        if i == 0 and ln.startswith("accession"):
            continue
        if not ln.strip():
            continue
        parts = ln.split("\t")
        if len(parts) < 2:
            continue
        acc = parts[0].strip()
        if not acc:
            continue
        countries = [c.strip() for c in parts[1].split(";") if c.strip()]
        rows.append((acc, countries))
    return rows


def existing_city_ids(country: str) -> set[str]:
    """Accessions already listed under lists/<country>/ (except rest_of_country)."""
    ids: set[str] = set()
    d = LISTS / country
    if not d.is_dir():
        return ids
    for path in d.glob("*.txt"):
        if path.stem == REST_SLUG:
            continue
        for ln in path.read_text().splitlines():
            t = ln.strip()
            if t and not t.startswith("#"):
                ids.add(t.split()[0])
    return ids


def write_list(path: Path, accessions: list[str], header: str, dry_run: bool) -> int:
    lines = [f"# {header}", *accessions]
    text = "\n".join(lines) + ("\n" if lines else "")
    if dry_run:
        return len(accessions)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)
    return len(accessions)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--catalog", type=Path, default=CATALOG)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    if not args.catalog.exists():
        raise SystemExit(f"missing catalog {args.catalog}; run scripts/fetch_pride_catalog.py first")

    cfg = yaml.safe_load((ROOT / "config.yml").read_text())
    pride_to_slug = build_pride_to_slug(cfg)
    campaign_slugs = {
        s for s in (cfg.get("countries") or {}) if s not in (UNMAPPED, "affinity_pad")
    }

    catalog = read_catalog(args.catalog)
    by_slug: dict[str, set[str]] = defaultdict(set)
    no_country: set[str] = set()
    other_by_pride: dict[str, set[str]] = defaultdict(set)
    pride_name_counts: Counter[str] = Counter()
    multi_country = 0

    for acc, countries in catalog:
        if not countries:
            no_country.add(acc)
            continue
        if len(countries) > 1:
            multi_country += 1
        # Assign to the first campaign country match; else first unknown pride name.
        assigned = False
        for cname in countries:
            pride_name_counts[cname] += 1
            slug = pride_to_slug.get(cname.lower())
            if slug and slug in campaign_slugs:
                by_slug[slug].add(acc)
                assigned = True
                break
        if not assigned:
            other_by_pride[countries[0]].add(acc)

    other_all = sorted({a for ids in other_by_pride.values() for a in ids})

    coverage_rows: list[dict[str, str | int]] = []
    rest_written = 0
    for slug in sorted(campaign_slugs):
        catalog_ids = by_slug.get(slug, set())
        already = existing_city_ids(slug)
        rest = sorted(catalog_ids - already)
        n = write_list(
            LISTS / slug / f"{REST_SLUG}.txt",
            rest,
            f"PRIDE catalog remainder for {slug} (not in city keyword manifests)",
            args.dry_run,
        )
        rest_written += n
        coverage_rows.append({
            "bucket": slug,
            "kind": "country",
            "catalog": len(catalog_ids),
            "already_listed": len(catalog_ids & already),
            "rest_of_country": n,
            "pride_names": "",
        })

    n_no = write_list(
        LISTS / UNMAPPED / "no_country.txt",
        sorted(no_country),
        "PRIDE projects with empty/missing countries[]",
        args.dry_run,
    )
    n_other = write_list(
        LISTS / UNMAPPED / "other_countries.txt",
        other_all,
        "PRIDE countries not mapped to a campaign slug",
        args.dry_run,
    )
    coverage_rows.append({
        "bucket": "no_country",
        "kind": "unmapped",
        "catalog": n_no,
        "already_listed": 0,
        "rest_of_country": n_no,
        "pride_names": "",
    })
    coverage_rows.append({
        "bucket": "other_countries",
        "kind": "unmapped",
        "catalog": n_other,
        "already_listed": 0,
        "rest_of_country": n_other,
        "pride_names": ";".join(
            f"{k}:{len(v)}" for k, v in sorted(other_by_pride.items(), key=lambda kv: -len(kv[1]))
        ),
    })

    if not args.dry_run:
        COVERAGE.parent.mkdir(parents=True, exist_ok=True)
        with COVERAGE.open("w", newline="") as fh:
            w = csv.DictWriter(
                fh,
                fieldnames=["bucket", "kind", "catalog", "already_listed", "rest_of_country", "pride_names"],
                delimiter="\t",
            )
            w.writeheader()
            w.writerows(coverage_rows)

    listed_unique = set()
    for country_dir in LISTS.iterdir() if LISTS.is_dir() else []:
        if not country_dir.is_dir():
            continue
        for path in country_dir.glob("*.txt"):
            for ln in path.read_text().splitlines():
                t = ln.strip()
                if t and not t.startswith("#"):
                    listed_unique.add(t.split()[0])

    print(f"catalog accessions: {len(catalog)}")
    print(f"multi-country records: {multi_country}")
    print(f"rest_of_country lines written: {rest_written}")
    print(f"unmapped no_country: {n_no}; other_countries: {n_other}")
    print(f"unique listed after sync: {len(listed_unique)}")
    print(f"coverage: {len(listed_unique)}/{len(catalog)} "
          f"({100.0 * len(listed_unique) / max(len(catalog), 1):.1f}%)")
    if other_by_pride:
        top = sorted(other_by_pride.items(), key=lambda kv: -len(kv[1]))[:15]
        print("top unmapped PRIDE countries:")
        for name, ids in top:
            print(f"  {name}: {len(ids)}")
    if not args.dry_run:
        print(f"wrote {COVERAGE.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
