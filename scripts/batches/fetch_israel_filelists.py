"""Fetch accession-scoped PRIDE file lists for unannotated Israeli candidates."""

import csv
import json
import re
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
all_accessions = set()
corpus = set()
for path in (ROOT / "results/israel").glob("*_candidates.tsv"):
    with path.open(newline="") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            if row["verdict"] != "confirmed":
                continue
            all_accessions.add(row["accession"])
            if row["in_corpus"].strip() == "yes":
                corpus.add(row["accession"])
local = {
    match.group()
    for path in (ROOT / "annotations").glob("PXD*")
    if (match := re.match(r"PXD\d{6}", path.name))
}
accessions = sorted(all_accessions - corpus - local)


def get_json(url):
    last_error = None
    for attempt in range(3):
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "NordicSDRF Israel batch/1.0"})
            with urllib.request.urlopen(request, timeout=40) as response:
                return json.load(response)
        except Exception as error:
            last_error = error
            time.sleep(1 + attempt * 2)
    raise last_error


def fetch(accession):
    directory = ROOT / "scratchpad" / accession
    directory.mkdir(exist_ok=True)
    path = directory / "files.json"
    if path.exists():
        files = json.loads(path.read_text())
    else:
        files = []
        page = 0
        while True:
            url = f"https://www.ebi.ac.uk/pride/ws/archive/v2/projects/{accession}/files?page={page}&pageSize=1000"
            batch = get_json(url)
            if not isinstance(batch, list):
                raise ValueError(f"{accession}: expected file list")
            files.extend(batch)
            if len(batch) < 1000:
                break
            page += 1
        path.write_text(json.dumps(files, indent=2) + "\n")
    if any(accession not in item.get("projectAccessions", []) for item in files):
        raise ValueError(f"{accession}: file accession mismatch")
    return accession, len(files)


errors = []
with ThreadPoolExecutor(max_workers=6) as pool:
    futures = {pool.submit(fetch, accession): accession for accession in accessions}
    for count, future in enumerate(as_completed(futures), 1):
        try:
            accession, nfiles = future.result()
            if count % 20 == 0 or count == len(accessions):
                print(f"{count}/{len(accessions)} complete (latest {accession}: {nfiles} files)", flush=True)
        except Exception as error:
            errors.append((futures[future], str(error)))
            print(f"ERROR {futures[future]}: {error}", flush=True)
print(f"eligible={len(accessions)} errors={len(errors)}", flush=True)
if errors:
    raise SystemExit(1)
