"""Inventory unannotated Caribbean-affiliated PRIDE projects with vendor RAW data.

Include island countries and territories, plus Belize, Guyana, and Suriname as
Caribbean Community members. Confirm each search hit against its PRIDE project
record; a country word in a title is not enough to establish affiliation.
"""

from __future__ import annotations

import csv
import json
import re
import subprocess
import time
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "results/caribbean"
PRIDE = "https://www.ebi.ac.uk/pride/ws/archive/v2"
CORPUS = ROOT.parent / "sdrf-annotated-datasets"
USER_AGENT = "NordicSDRF Caribbean batch/1.0"
COUNTRIES = (
    "Anguilla", "Antigua and Barbuda", "Aruba", "Bahamas", "Barbados",
    "Belize", "Bermuda", "British Virgin Islands", "Cayman Islands",
    "Cuba", "Curacao", "Curaçao", "Dominica", "Dominican Republic",
    "Grenada", "Guadeloupe", "Guyana", "Haiti", "Jamaica", "Martinique",
    "Montserrat", "Puerto Rico", "Saint Kitts and Nevis", "Saint Lucia",
    "Saint Martin", "Saint Vincent and the Grenadines", "Sint Maarten",
    "Suriname", "Trinidad and Tobago", "Turks and Caicos", "US Virgin Islands",
    "Virgin Islands",
)
NORMALIZED = {x.casefold() for x in COUNTRIES}


def get(url: str):
    last_error = None
    for attempt in range(3):
        try:
            request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(request, timeout=60) as response:
                return json.load(response), int(response.headers.get("total_records", "0") or 0)
        except Exception as error:
            last_error = error
            time.sleep(attempt + 1)
    raise last_error


def search(keyword: str) -> set[str]:
    q = urllib.parse.quote(keyword)
    first, total = get(f"{PRIDE}/search/projects?keyword={q}&pageSize=100&page=0")
    accessions = {item["accession"] for item in first}
    for page in range(1, (total + 99) // 100):
        items, _ = get(f"{PRIDE}/search/projects?keyword={q}&pageSize=100&page={page}")
        accessions.update(item["accession"] for item in items)
    if len(accessions) != total:
        raise ValueError(f"{keyword}: pagination mismatch {len(accessions)} != {total}")
    return accessions


def project_record(accession: str) -> dict:
    cache = ROOT / "scratchpad" / accession / "project.json"
    if cache.exists():
        project = json.loads(cache.read_text())
    else:
        project, _ = get(f"{PRIDE}/projects/{accession}")
        cache.parent.mkdir(parents=True, exist_ok=True)
        cache.write_text(json.dumps(project, indent=2) + "\n")
    if project.get("accession") != accession:
        raise ValueError(f"{accession}: project accession mismatch")
    return project


def file_inventory(accession: str) -> list[dict]:
    cache = ROOT / "scratchpad" / accession / "files.json"
    if cache.exists():
        files = json.loads(cache.read_text())
    else:
        files = []
        page = 0
        while True:
            batch, _ = get(f"{PRIDE}/projects/{accession}/files?page={page}&pageSize=1000")
            files.extend(batch)
            if len(batch) < 1000:
                break
            page += 1
        cache.parent.mkdir(parents=True, exist_ok=True)
        cache.write_text(json.dumps(files, indent=2) + "\n")
    if any(accession not in item.get("projectAccessions", []) for item in files):
        raise ValueError(f"{accession}: file accession mismatch")
    return files


def affiliation(project: dict) -> str | None:
    people = (project.get("submitters") or []) + (project.get("labPIs") or [])
    for country in project.get("countries") or []:
        if country.casefold() in NORMALIZED:
            return country
    for person in people:
        country = (person.get("country") or "").casefold()
        address = (person.get("affiliation") or "").casefold()
        for candidate in COUNTRIES:
            name = candidate.casefold()
            if country == name or re.search(r"(?<!\w)" + re.escape(name) + r"(?!\w)", address):
                return candidate
    return None


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    hits: set[str] = set()
    with ThreadPoolExecutor(max_workers=8) as pool:
        futures = {pool.submit(search, name): name for name in COUNTRIES}
        for future in as_completed(futures):
            found = future.result()
            hits.update(found)
            print(f"{futures[future]}: {len(found)}", flush=True)
    tree = subprocess.check_output(
        ["git", "-C", str(CORPUS), "ls-tree", "-r", "--name-only", "upstream/main"], text=True
    )
    corpus = set(re.findall(r"(?:datasets|sandbox)/(PXD\d{6})/", tree))
    local = {
        match.group() for path in (ROOT / "annotations").glob("PXD*")
        if (match := re.match(r"PXD\d{6}", path.name))
    }
    screen = sorted(hits - corpus - local)
    projects: dict[str, dict] = {}
    with ThreadPoolExecutor(max_workers=8) as pool:
        futures = {pool.submit(project_record, accession): accession for accession in screen}
        for future in as_completed(futures):
            projects[futures[future]] = future.result()
    confirmed = {p: (project, affiliation(project)) for p, project in projects.items() if affiliation(project)}
    inventories: dict[str, list[dict]] = {}
    with ThreadPoolExecutor(max_workers=8) as pool:
        futures = {pool.submit(file_inventory, accession): accession for accession in confirmed}
        for future in as_completed(futures):
            inventories[futures[future]] = future.result()
    rows = []
    for accession, (project, country) in confirmed.items():
        files = inventories[accession]
        raw = [f for f in files if (f.get("fileCategory") or {}).get("value") == "RAW"]
        vendor = [f for f in raw if re.search(r"\.(?:raw|wiff|d|mzml)$", f.get("fileName", ""), re.I)]
        if any(f.get("fileName", "").lower().endswith(".sdrf.tsv") for f in files):
            status = "deposited SDRF"
        elif not vendor:
            status = "no individual vendor spectra"
        elif any(f.get("fileSizeBytes") is None for f in raw):
            status = "missing RAW sizes"
        else:
            status = "eligible"
        rows.append((accession, country, sum(f.get("fileSizeBytes") or 0 for f in raw),
                     len(raw), len(vendor), len(files), status, project.get("title", "")))
    rows.sort(key=lambda row: (row[6] != "eligible", row[2], row[0]))
    with (OUT / "inventory.tsv").open("w", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(["accession", "affiliation", "raw_bytes", "raw_entries",
                         "vendor_entries", "all_files", "status", "title"])
        writer.writerows(rows)
    summary = {"search_hits": len(hits), "unannotated_screened": len(screen),
               "confirmed_affiliations": len(confirmed),
               "eligible": sum(row[6] == "eligible" for row in rows),
               "countries": list(COUNTRIES)}
    (OUT / "selection_summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(summary, flush=True)


if __name__ == "__main__":
    main()
