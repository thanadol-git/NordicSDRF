#!/usr/bin/env python3
"""Download every public PRIDE project accession + countries into results/pride_catalog/.

PRIDE Archive v2 `/projects` exposes ~42–43k public projects (pageSize max 100).
This is the inventory used by `sync_pride_catalog.py` to fill country manifests
beyond city keyword searches.

    python scripts/fetch_pride_catalog.py
    python scripts/fetch_pride_catalog.py --resume --workers 12
    python scripts/fetch_pride_catalog.py --affiliations-only   # refresh affiliations.tsv only

Also writes `affiliations.tsv` (accession, lab-PI affiliations, submitter
affiliations; ` | `-joined) for `assign_catalog_cities.py`.
"""
from __future__ import annotations

import argparse
import json
import sys
import threading
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "results" / "pride_catalog"
OUT_TSV = OUT_DIR / "projects.tsv"
AFF_TSV = OUT_DIR / "affiliations.tsv"
PRIDE = "https://www.ebi.ac.uk/pride/ws/archive/v2/projects"
PAGE_SIZE = 100


def load_existing(path: Path) -> dict[str, str]:
    rows: dict[str, str] = {}
    if not path.exists():
        return rows
    for i, ln in enumerate(path.read_text().splitlines()):
        if i == 0 or not ln.strip():
            continue
        acc = ln.split("\t", 1)[0]
        rows[acc] = ln
    return rows


def write_tsv(path: Path, rows: dict[str, str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = ["accession\tcountries\ttitle"] + [rows[k] for k in sorted(rows)]
    path.write_text("\n".join(lines) + "\n")


def fetch_page(page: int) -> tuple[int, list[dict], str | None]:
    url = f"{PRIDE}?pageSize={PAGE_SIZE}&page={page}"
    last_err: Exception | None = None
    for attempt in range(6):
        try:
            with urllib.request.urlopen(url, timeout=60) as resp:
                total = resp.headers.get("total_records")
                data = json.load(resp)
            return page, data, total
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
            last_err = exc
            time.sleep(min(2 ** attempt, 20))
    raise RuntimeError(f"page {page} failed: {last_err}")


def row_from_project(p: dict) -> tuple[str, str] | None:
    acc = (p.get("accession") or "").strip()
    if not acc:
        return None
    countries = [c.strip() for c in (p.get("countries") or []) if (c or "").strip()]
    title = (p.get("title") or "")
    title = " ".join(title.replace("\t", " ").split())[:200]
    return acc, f"{acc}\t{';'.join(countries)}\t{title}"


def _affs(people: list | None) -> str:
    seen: list[str] = []
    for person in people or []:
        aff = " ".join(((person or {}).get("affiliation") or "").replace("|", "/").split())
        if aff and aff not in seen:
            seen.append(aff)
    return " | ".join(seen)


def aff_row_from_project(p: dict) -> tuple[str, str] | None:
    acc = (p.get("accession") or "").strip()
    if not acc:
        return None
    return acc, f"{acc}\t{_affs(p.get('labPIs'))}\t{_affs(p.get('submitters'))}"


def write_aff_tsv(path: Path, rows: dict[str, str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = ["accession\tlab_pi_affiliations\tsubmitter_affiliations"] + [rows[k] for k in sorted(rows)]
    path.write_text("\n".join(lines) + "\n")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--resume", action="store_true", help="keep rows already in projects.tsv")
    ap.add_argument("--workers", type=int, default=10, help="parallel page fetches")
    ap.add_argument("--affiliations-only", action="store_true",
                    help="rewrite affiliations.tsv only; leave projects.tsv untouched")
    args = ap.parse_args()
    affs: dict[str, str] = {}

    rows = load_existing(OUT_TSV) if args.resume else {}
    lock = threading.Lock()
    print(f"start {datetime.now(timezone.utc).isoformat()} existing={len(rows)}", flush=True)

    _, data0, total_hdr = fetch_page(0)
    total = int(total_hdr or 0) or len(data0)
    n_pages = (total + PAGE_SIZE - 1) // PAGE_SIZE
    print(f"total_records={total} pages={n_pages} workers={args.workers}", flush=True)

    def ingest(batch: list[dict]) -> None:
        with lock:
            for p in batch:
                got = row_from_project(p)
                if got:
                    rows[got[0]] = got[1]
                got = aff_row_from_project(p)
                if got:
                    affs[got[0]] = got[1]

    ingest(data0)
    done_pages = {0}
    if not args.affiliations_only:
        write_tsv(OUT_TSV, rows)

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futures = {pool.submit(fetch_page, page): page for page in range(1, n_pages)}
        for fut in as_completed(futures):
            page, batch, _ = fut.result()
            ingest(batch)
            with lock:
                done_pages.add(page)
                n_done = len(done_pages)
                n_rows = len(rows)
                if n_done % 20 == 0 or n_done == n_pages:
                    if not args.affiliations_only:
                        write_tsv(OUT_TSV, rows)
                    print(f"pages {n_done}/{n_pages} rows={n_rows}", flush=True)

    if not args.affiliations_only:
        write_tsv(OUT_TSV, rows)
    write_aff_tsv(AFF_TSV, affs)
    print(f"affiliations: {sum(1 for v in affs.values() if v.split(chr(9), 1)[1].strip())} "
          f"projects with any -> {AFF_TSV}", flush=True)
    print(f"done {datetime.now(timezone.utc).isoformat()} rows={len(rows)} -> {OUT_TSV}", flush=True)
    if total and abs(len(rows) - total) > 50:
        print(f"warning: row count {len(rows)} vs total_records {total}", file=sys.stderr)


if __name__ == "__main__":
    main()
