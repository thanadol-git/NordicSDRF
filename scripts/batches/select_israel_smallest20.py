"""Select 20 smallest untouched Israeli PXDs by total PRIDE RAW bytes."""

import csv
import json
import os
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "results/israel/smallest20_batch.tsv"
EXCLUDE_RAW_MISLABELS = {"PXD020884"}  # only RAW-category file is a Skyline .sky project
CORPUS_REPO = Path(os.environ.get("NORDICSDRF_CORPUS_REPO", ROOT.parent / "sdrf-annotated-datasets"))


def rows(path):
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


candidate_titles = {}
candidate_cities = {}
flagged_corpus = set()
for path in (ROOT / "results/israel").glob("*_candidates.tsv"):
    city = path.stem.removesuffix("_candidates")
    for row in rows(path):
        if row["verdict"] != "confirmed":
            continue
        accession = row["accession"]
        candidate_titles.setdefault(accession, row["title"])
        candidate_cities.setdefault(accession, set()).add(city)
        if row["in_corpus"].strip() == "yes":
            flagged_corpus.add(accession)

corpus_tree = subprocess.check_output(
    ["git", "-C", str(CORPUS_REPO),
     "ls-tree", "-r", "--name-only", "upstream/main"], text=True
)
current_corpus = {
    match.group(1)
    for match in re.finditer(r"(?:datasets|sandbox)/(PXD\d{6})/", corpus_tree)
}
local = {
    match.group()
    for path in (ROOT / "annotations").glob("PXD*")
    if (match := re.match(r"PXD\d{6}", path.name))
}
previous = {row["accession"]: row for row in rows(OUT)} if OUT.exists() else {}
eligible = []
for accession, title in candidate_titles.items():
    if accession in EXCLUDE_RAW_MISLABELS:
        continue
    if accession in flagged_corpus | current_corpus | local and accession not in previous:
        continue
    path = ROOT / "scratchpad" / accession / "files.json"
    if not path.exists():
        raise SystemExit(f"missing PRIDE file list for {accession}")
    files = json.loads(path.read_text())
    if not all(accession in item.get("projectAccessions", []) for item in files):
        raise SystemExit(f"PRIDE file accession mismatch for {accession}")
    raw = [item for item in files if item.get("fileCategory", {}).get("value") == "RAW"]
    if not raw:
        continue
    if any(item.get("fileSizeBytes") is None for item in raw):
        raise SystemExit(f"unknown RAW size for {accession}")
    eligible.append((sum(item["fileSizeBytes"] for item in raw), accession,
                     len(raw), len(files), title))

selected = sorted(eligible)[:20]
if len(selected) != 20:
    raise SystemExit(f"expected 20, found {len(selected)}")
with OUT.open("w", newline="") as handle:
    writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
    writer.writerow(["batch_order", "accession", "pride_raw_bytes", "pride_raw_count",
                     "total_file_count", "cities", "annotation_status", "title"])
    for order, (size, accession, raw_count, total_count, title) in enumerate(selected, 1):
        project_path = ROOT / "scratchpad" / accession / "project.json"
        if project_path.exists():
            project = json.loads(project_path.read_text())
            if project.get("accession") != accession:
                raise SystemExit(f"PRIDE project accession mismatch for {accession}")
            title = project.get("title") or title
        status = previous.get(accession, {}).get("annotation_status", "queued: evidence review")
        writer.writerow([order, accession, size, raw_count, total_count,
                         ",".join(sorted(candidate_cities[accession])), status, title])
print(f"wrote {OUT}: {len(selected)} PXDs from {len(eligible)} eligible accessions")
