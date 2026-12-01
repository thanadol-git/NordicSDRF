"""Build the PXD053261 draft from its accession-bound PRIDE file list."""

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
EVIDENCE = Path(__file__).resolve().parent
FILES = json.loads((EVIDENCE / "files.json").read_text())
RAW = [x["fileName"] for x in FILES if x["fileCategory"]["value"] == "RAW"]
assert len(RAW) == len(set(RAW)) == 8
assert all("PXD053261" in x["projectAccessions"] for x in FILES)

pattern = re.compile(r"^QE_HF_07012022_PR1498_EVP_(FOXC1|IgG)_(Bt549|Hs578t)_R([12])\.raw$")
fields = [
    "source name", "characteristics[organism]", "characteristics[organism part]",
    "characteristics[cell type]", "characteristics[cell line]",
    "characteristics[cellosaurus accession]", "characteristics[cellosaurus name]",
    "characteristics[disease]", "characteristics[material type]",
    "characteristics[biological replicate]", "characteristics[sex]",
    "characteristics[age]",
    "assay name", "technology type", "comment[technical replicate]",
    "comment[data file]", "comment[sdrf version]", "comment[sdrf template]",
    "comment[sdrf template]", "comment[sdrf template]",
    "comment[sdrf annotation tool]", "comment[proteomics data acquisition method]",
    "comment[instrument]", "comment[cleavage agent details]", "comment[label]",
    "comment[fraction identifier]", "comment[dissociation method]",
    "comment[precursor mass tolerance]", "comment[fragment mass tolerance]",
    "comment[modification parameters]",
    "comment[bait]", "factor value[cell line]", "factor value[bait]",
]
rows = []
for filename in sorted(RAW):
    match = pattern.fullmatch(filename)
    assert match, filename
    bait, code, replicate = match.groups()
    line, accession, age = (
        ("BT-549", "CVCL_1092", "72Y") if code == "Bt549"
        else ("Hs 578T", "CVCL_0332", "74Y")
    )
    rows.append([
        f"{code}-{bait}-R{replicate}", "Homo sapiens", "breast", "not available",
        line, accession, line, "breast cancer", "cell line", replicate,
        "female", age, filename.removesuffix(".raw"),
        "proteomic profiling by mass spectrometry", "1", filename, "v1.1.0",
        "NT=ms-proteomics;VV=v1.1.0", "NT=human;VV=v1.1.0",
        "NT=cell-lines;VV=v1.1.0", "manual curation",
        "NT=Data-dependent acquisition;AC=PRIDE:0000627",
        "NT=Q Exactive HF;AC=MS:1002523", "NT=Trypsin;AC=MS:1001251",
        "label free sample", "1", "not available", "not available",
        "not available", "not available", bait, line, bait,
    ])

assert all(len(row) == len(fields) for row in rows)
with (ROOT / "annotations/PXD053261.sdrf.tsv").open("w", newline="") as handle:
    writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
    writer.writerow(fields)
    writer.writerows(rows)
