"""Build the PXD070849 pooled dentin SDRF from PRIDE's RAW list."""

import csv
import json
from pathlib import Path

root = Path(__file__).resolve().parents[3]
evidence = Path(__file__).resolve().parent
project = json.loads((evidence / "project.json").read_text())
files = json.loads((evidence / "files.json").read_text())
assert project["accession"] == "PXD070849"
raw = sorted(f["fileName"] for f in files if f["fileCategory"]["value"] == "RAW")
assert len(raw) == len(set(raw)) == 36
assert all(n.startswith("DIA_Prot_50cm_") and n.endswith(".raw") for n in raw)

def workflow(name):
    if "_SCX_" in name:
        return "strong cation exchange"
    if "_HpH_" in name:
        return "high-pH reversed-phase chromatography"
    if "_GelFrac_" in name:
        return "SDS-PAGE"
    assert "_EDTA_" in name, name
    return "no fractionation"

groups = {kind: sorted(n for n in raw if workflow(n) == kind)
          for kind in sorted(set(map(workflow, raw)))}
fraction = {n: i for names in groups.values() for i, n in enumerate(names, 1)}
unfractionated_run = {n: i for i, n in enumerate(groups["no fractionation"], 1)}
source = {
    "no fractionation": "pooled-human-dentin-unfractionated",
    "SDS-PAGE": "pooled-human-dentin-gel-aliquot",
    "strong cation exchange": "pooled-human-dentin-scx-aliquot",
    "high-pH reversed-phase chromatography": "pooled-human-dentin-hph-aliquot",
}
fields = [
    "source name", "characteristics[organism]", "characteristics[organism part]",
    "characteristics[disease]", "characteristics[material type]",
    "characteristics[biological replicate]", "characteristics[age]",
    "characteristics[sex]", "assay name", "technology type",
    "comment[technical replicate]", "comment[data file]",
    "comment[sdrf version]", "comment[sdrf template]", "comment[sdrf template]",
    "comment[sdrf template]",
    "comment[sdrf annotation tool]", "comment[proteomics data acquisition method]",
    "comment[instrument]", "comment[cleavage agent details]", "comment[label]",
    "comment[fraction identifier]", "comment[dissociation method]",
    "comment[precursor mass tolerance]", "comment[fragment mass tolerance]",
    "comment[modification parameters]", "comment[fractionation workflow]",
    "factor value[fractionation workflow]",
]
rows = []
for name in raw:
    method = workflow(name)
    rows.append([
        source[method], "Homo sapiens", "dentin", "not available",
        "tissue", "pooled", "not available", "not available",
        name.removesuffix(".raw"), "proteomic profiling by mass spectrometry",
        str(unfractionated_run[name]) if method == "no fractionation" else "1",
        name, "v1.1.0", "NT=ms-proteomics;VV=v1.1.0",
        "NT=human;VV=v1.1.0", "NT=dia-acquisition;VV=v1.1.0",
        "manual curation",
        "Data-independent acquisition",
        "NT=Orbitrap Exploris 480;AC=MS:1003028",
        "NT=Trypsin;AC=MS:1001251", "label free sample",
        str(fraction[name] if method != "no fractionation" else 1),
        "not available", "not available", "not available", "not available",
        method, method,
    ])
assert all(len(row) == len(fields) for row in rows)
with (root / "annotations/PXD070849.sdrf.tsv").open("w", newline="") as handle:
    writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
    writer.writerow(fields)
    writer.writerows(rows)
