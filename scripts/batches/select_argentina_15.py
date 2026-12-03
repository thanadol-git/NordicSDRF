"""Select 15 smallest untouched Argentina-affiliated PXDs by PRIDE RAW bytes."""

import csv
import argparse
import json
import re
import subprocess
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "results/argentina/smallest15_batch.tsv"
CORPUS = ROOT.parent / "sdrf-annotated-datasets"

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--refresh", action="store_true", help="recompute the selection")
args = parser.parse_args()
if OUT.exists() and not args.refresh:
    print(f"selection already exists: {OUT}; use --refresh to recompute")
    raise SystemExit(0)
existing_status = {}
if OUT.exists():
    with OUT.open(newline="") as handle:
        existing_status = {
            row["accession"]: row["annotation_status"]
            for row in csv.DictReader(handle, delimiter="\t")
        }


def get_json(url):
    error = None
    for attempt in range(3):
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "NordicSDRF Argentina batch/1.0"})
            with urllib.request.urlopen(request, timeout=40) as response:
                return json.load(response)
        except Exception as exc:
            error = exc
            time.sleep(1 + 2 * attempt)
    raise error


candidate_titles = {}
candidate_source_searches = {}
flagged_corpus = set()
for path in (ROOT / "results/argentina").glob("*_candidates.tsv"):
    source_search = path.stem.removesuffix("_candidates")
    with path.open(newline="") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            if row["verdict"] != "confirmed":
                continue
            accession = row["accession"]
            candidate_titles.setdefault(accession, row["title"])
            candidate_source_searches.setdefault(accession, set()).add(source_search)
            if row["in_corpus"].strip() == "yes":
                flagged_corpus.add(accession)

tree = subprocess.check_output(
    ["git", "-C", str(CORPUS), "ls-tree", "-r", "--name-only", "upstream/main"], text=True
)
current_corpus = set(re.findall(r"(?:datasets|sandbox)/(PXD\d{6})/", tree))
local = {
    match.group()
    for path in (ROOT / "annotations").glob("PXD*")
    if (match := re.match(r"PXD\d{6}", path.name))
}
eligible = sorted((set(candidate_titles) - flagged_corpus - current_corpus - local)
                  | (set(existing_status) & set(candidate_titles)))


def fetch(accession):
    directory = ROOT / "scratchpad" / accession
    directory.mkdir(exist_ok=True)
    path = directory / "files.json"
    if path.exists() and len(json.loads(path.read_text())) < 100:
        files = json.loads(path.read_text())
    else:
        files = []
        page = 0
        while True:
            batch = get_json(
                f"https://www.ebi.ac.uk/pride/ws/archive/v2/projects/{accession}/files"
                f"?page={page}&pageSize=100"
            )
            if not isinstance(batch, list):
                raise ValueError(f"{accession}: expected file list")
            files.extend(batch)
            if len(batch) < 100:
                break
            page += 1
        path.write_text(json.dumps(files, indent=2) + "\n")
    if any(accession not in item.get("projectAccessions", []) for item in files):
        raise ValueError(f"{accession}: file accession mismatch")
    raw = [item for item in files if item.get("fileCategory", {}).get("value") == "RAW"]
    if not raw or any(item.get("fileSizeBytes") is None for item in raw):
        return accession, None
    return accession, (sum(item["fileSizeBytes"] for item in raw), len(raw), len(files))


ranked = []
with ThreadPoolExecutor(max_workers=6) as pool:
    futures = {pool.submit(fetch, accession): accession for accession in eligible}
    for future in as_completed(futures):
        accession, counts = future.result()
        if counts is not None:
            ranked.append((*counts, accession))
selected = sorted(ranked)[:15]
if len(selected) != 15:
    raise SystemExit(f"expected 15 with RAW files, found {len(selected)}")


def project_title(accession):
    path = ROOT / "scratchpad" / accession / "project.json"
    if path.exists():
        project = json.loads(path.read_text())
    else:
        project = get_json(f"https://www.ebi.ac.uk/pride/ws/archive/v2/projects/{accession}")
        path.write_text(json.dumps(project, indent=2) + "\n")
    if project.get("accession") != accession:
        raise ValueError(f"{accession}: project accession mismatch")
    return project.get("title") or candidate_titles[accession]


with ThreadPoolExecutor(max_workers=6) as pool:
    titles = dict(zip((item[3] for item in selected),
                      pool.map(project_title, (item[3] for item in selected))))

OUT.parent.mkdir(exist_ok=True)
with OUT.open("w", newline="") as handle:
    writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
    writer.writerow(["batch_order", "accession", "pride_raw_bytes", "pride_raw_count",
                     "total_file_count", "source_searches", "annotation_status", "title"])
    for order, (size, raw_count, total_count, accession) in enumerate(selected, 1):
        writer.writerow([order, accession, size, raw_count, total_count,
                         ",".join(sorted(candidate_source_searches[accession])),
                         existing_status.get(accession, "queued: evidence review"),
                         titles[accession]])
print(f"wrote {OUT}: 15 PXDs from {len(ranked)} eligible RAW deposits")
