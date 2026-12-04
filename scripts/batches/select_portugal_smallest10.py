"""Select ten smallest unannotated Portugal-affiliated PRIDE datasets by RAW bytes.

The PRIDE full-text Portugal search is supplemented by existing city manifests. Its
search summaries include submitter affiliations and file names; the complete
accession-scoped file inventories supply the sizes used for ranking.
"""

from __future__ import annotations

import csv
import json
import re
import subprocess
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "results/portugal"
PRIDE = "https://www.ebi.ac.uk/pride/ws/archive/v2"
CORPUS = ROOT.parent / "sdrf-annotated-datasets"
USER_AGENT = "NordicSDRF Portugal smallest-10 batch/1.0"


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


def search_portugal() -> dict[str, dict]:
    first, total = get(f"{PRIDE}/search/projects?keyword=Portugal&pageSize=100&page=0")
    pages = (total + 99) // 100
    records = {record["accession"]: record for record in first}
    with ThreadPoolExecutor(max_workers=6) as pool:
        futures = {
            pool.submit(get, f"{PRIDE}/search/projects?keyword=Portugal&pageSize=100&page={page}"): page
            for page in range(1, pages)
        }
        for future in as_completed(futures):
            batch, _ = future.result()
            records.update((record["accession"], record) for record in batch)
    if len(records) != total:
        raise ValueError(f"PRIDE search pagination mismatch: {len(records)} != {total}")
    return records


def file_inventory(accession: str) -> list[dict]:
    cache = ROOT / "scratchpad" / accession / "files.json"
    if cache.exists():
        files = json.loads(cache.read_text())
    else:
        files = []
        page = 0
        while True:
            batch, _ = get(f"{PRIDE}/projects/{accession}/files?page={page}&pageSize=1000")
            if not isinstance(batch, list):
                raise ValueError(f"{accession}: expected file list")
            files.extend(batch)
            if len(batch) < 1000:
                break
            page += 1
        cache.parent.mkdir(parents=True, exist_ok=True)
        cache.write_text(json.dumps(files, indent=2) + "\n")
    if any(accession not in item.get("projectAccessions", []) for item in files):
        raise ValueError(f"{accession}: file accession mismatch")
    return files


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


def is_portugal(project: dict) -> bool:
    return ("Portugal" in project.get("countries", []) or any(
        (person.get("country") or "").lower() == "portugal" or
        "portugal" in (person.get("affiliation") or "").lower()
        for person in (project.get("submitters") or []) + (project.get("labPIs") or [])
    ))


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    summaries = search_portugal()
    city_manifest = {
        accession.strip()
        for path in (ROOT / "lists/portugal").glob("*.txt")
        for accession in path.read_text().splitlines()
        if accession.strip().startswith("PXD")
    }
    tree = subprocess.check_output(
        ["git", "-C", str(CORPUS), "ls-tree", "-r", "--name-only", "upstream/main"],
        text=True,
    )
    corpus = set(re.findall(r"(?:datasets|sandbox)/(PXD\d{6})/", tree))
    local = {
        match.group() for path in (ROOT / "annotations").glob("PXD*")
        if (match := re.match(r"PXD\d{6}", path.name))
    }
    unscreened = sorted((summaries.keys() | city_manifest) - corpus - local)
    unscreened = [accession for accession in unscreened if accession.startswith("PXD")]
    print(f"PRIDE Portugal search: {len(summaries)}; unannotated hits to screen: {len(unscreened)}", flush=True)
    projects = {}
    with ThreadPoolExecutor(max_workers=8) as pool:
        futures = {pool.submit(project_record, accession): accession for accession in unscreened}
        for n, future in enumerate(as_completed(futures), 1):
            accession = futures[future]
            projects[accession] = future.result()
            if n % 50 == 0 or n == len(unscreened):
                print(f"project records: {n}/{len(unscreened)}", flush=True)
    confirmed = {accession: project for accession, project in projects.items() if is_portugal(project)}
    eligible = sorted(confirmed)
    print(f"confirmed unannotated Portugal projects: {len(eligible)}", flush=True)

    inventory = {}
    with ThreadPoolExecutor(max_workers=8) as pool:
        futures = {pool.submit(file_inventory, accession): accession for accession in eligible}
        for n, future in enumerate(as_completed(futures), 1):
            accession = futures[future]
            inventory[accession] = future.result()
            if n % 25 == 0 or n == len(eligible):
                print(f"file lists: {n}/{len(eligible)}", flush=True)

    candidates = []
    for accession in eligible:
        project = confirmed[accession]
        files = inventory[accession]
        # A deposited design file is already an annotation candidate. Do not
        # silently create a second SDRF for the same project.
        if any(item.get("fileName", "").lower().endswith(".sdrf.tsv") for item in files):
            continue
        raw = [item for item in files if (item.get("fileCategory") or {}).get("value") == "RAW"]
        vendor = [item for item in raw if re.search(r"\.(?:raw|wiff|d|mzml)$", item.get("fileName", ""), re.I)]
        # A .wiff.scan file is a sidecar to the matching .wiff, and contributes
        # to its bytes but not to the acquisition count.
        if not vendor or any(item.get("fileSizeBytes") is None for item in raw):
            continue
        candidates.append((sum(item["fileSizeBytes"] for item in raw), accession,
                           len(raw), len(vendor), len(files),
                           confirmed[accession].get("title", "")))
    candidates.sort()
    selected = candidates[:10]
    if len(selected) != 10:
        raise ValueError(f"only {len(selected)} eligible vendor-spectrum datasets")

    batch_path = OUT / "smallest10_batch.tsv"
    prior_status = {}
    if batch_path.exists():
        with batch_path.open(newline="") as handle:
            prior_status = {row["accession"]: row["status"] for row in csv.DictReader(handle, delimiter="\t")}
    with batch_path.open("w", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(["batch_order", "accession", "pride_raw_bytes", "pride_raw_entries",
                         "vendor_entries", "total_files", "status", "title"])
        for n, row in enumerate(selected, 1):
            size, accession, raw_count, vendor_count, total_count, title = row
            writer.writerow([n, accession, size, raw_count, vendor_count, total_count,
                             prior_status.get(accession, "queued: evidence review"), title])
    with (OUT / "selection_summary.json").open("w") as handle:
        json.dump({"search": "PRIDE Portugal full-text plus existing city manifests",
                   "search_hits": len(summaries), "unannotated_hits_screened": len(unscreened),
                   "confirmed_unannotated": len(eligible), "vendor_spectrum_candidates": len(candidates),
                   "selected": [row[1] for row in selected]}, handle, indent=2)
        handle.write("\n")
    print(f"selected {len(selected)} from {len(candidates)} vendor-spectrum candidates", flush=True)


if __name__ == "__main__":
    main()
