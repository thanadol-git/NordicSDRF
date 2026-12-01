"""Build PXD078124 from the sample and technical evidence tables.

The pinned builder supports one cleavage-agent column, while the deposit
specifies a two-enzyme digest. Expand that one declared table cell into two
adjacent, identically named SDRF columns after the standard build.
"""

import csv
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OUT = ROOT / "annotations/PXD078124.sdrf.tsv"

with (HERE / "technical.tsv").open(newline="") as handle:
    settings = dict(csv.reader(handle, delimiter="\t"))
enzymes = settings["comment[cleavage agent details]"].split("|")
assert enzymes == ["NT=Trypsin;AC=MS:1001251", "NT=Lys-C;AC=MS:1001309"]

with tempfile.TemporaryDirectory(prefix="pxd078124-build-") as temp_dir:
    base = Path(temp_dir) / "base.sdrf.tsv"
    subprocess.run(
        [
            "sdrf-tools", "build", "--samples", str(HERE / "samples.tsv"),
            "--technical", str(HERE / "technical.tsv"), "--files",
            str(HERE / "files.json"), "-t", "ms-proteomics", "-t", "human",
            "-t", "cell-lines", "-t", "dia-acquisition", "-o", str(base),
        ],
        check=True,
    )
    with base.open(newline="") as handle:
        rows = list(csv.reader(handle, delimiter="\t"))

header = rows[0]
column = "comment[cleavage agent details]"
assert header.count(column) == 1 and len(rows) == 9
position = header.index(column)
header.insert(position + 1, column)
for row in rows[1:]:
    assert row[position] == enzymes[0]
    row.insert(position + 1, enzymes[1])
    assert len(row) == len(header)

with OUT.open("w", newline="") as handle:
    writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
    writer.writerows(rows)
print(f"wrote {OUT}: {len(rows) - 1} rows x {len(header)} columns")
