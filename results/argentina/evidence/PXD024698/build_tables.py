"""Build a conservative source-only draft from the deposited study sample list."""

import csv
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
raws = json.loads((HERE / "raw_names.json").read_text())
assert raws == [f"VC{i:02d}.raw" for i in range(5, 17)]

fields = [
    "source name", "files", "label", "technical replicate",
    "characteristics[organism]", "characteristics[organism part]",
    "characteristics[biological replicate]",
    "characteristics[developmental stage]",
    "characteristics[disease]",
    "factor value[Trichoderma inoculation]",
    "factor value[Fusarium challenge]",
]
with (HERE / "samples.tsv").open("w", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t", lineterminator="\n")
    writer.writeheader()
    for sample_number, raw in enumerate(raws, 1):
        writer.writerow({
            "source name": raw.removesuffix(".raw"),
            "files": raw,
            "label": "label free sample",
            "technical replicate": "1",
            "characteristics[organism]": "Zea mays",
            "characteristics[organism part]": "corn silk",
            "characteristics[biological replicate]": str(sample_number),
            "characteristics[developmental stage]": "not available",
            "characteristics[disease]": "not available",
            "factor value[Trichoderma inoculation]": "not available",
            "factor value[Fusarium challenge]": "not available",
        })

technical = [
    ("comment[sdrf version]", "v1.1.0"),
    ("comment[sdrf annotation tool]", "manual curation"),
    ("comment[proteomics data acquisition method]", "NT=Data-dependent acquisition;AC=PRIDE:0000627"),
    ("comment[instrument]", "NT=Q Exactive;AC=MS:1001911"),
    ("comment[cleavage agent details]", "NT=Trypsin;AC=MS:1001251"),
    ("comment[dissociation method]", "NT=beam-type collision-induced dissociation;AC=MS:1000422"),
    ("comment[reduction reagent]", "NT=Dithiothreitol (DTT);AC=PRIDE:0000608"),
    ("comment[alkylation reagent]", "NT=iodoacetamide (IAA);AC=PRIDE:0000599"),
    ("comment[modification parameters]", "not available"),
]
with (HERE / "technical.tsv").open("w", newline="") as handle:
    writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
    writer.writerow(["column", "value"])
    writer.writerows(technical)
