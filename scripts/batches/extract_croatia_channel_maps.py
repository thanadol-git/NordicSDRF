"""Extract literal TMT assignments from three deposited Croatia batch workbooks.

Run after downloading the PRIDE workbooks into scratchpad/<PXD>/.
The pig intestine sheet does not identify which scheme row belongs to each RAW.
"""

import csv
from pathlib import Path

from openpyxl import load_workbook


ROOT = Path(__file__).resolve().parents[2]
SHEETS = {
    "PXD030446": ("Sample_list_and_TMT_scheme.xlsx", "TMT scheme", 3, 4),
    "PXD018827": ("TMTscheme.xlsx", "Sheet1", 3, 6),
    "PXD049261": ("TMT_labelling_scheme.xlsx", "Sheet1", 3, 6),
}


def extract(pxd: str, name: str, sheet_name: str, first: int, last: int) -> None:
    sheet = load_workbook(ROOT / "scratchpad" / pxd / name, read_only=True, data_only=True)[sheet_name]
    out = ROOT / "sandbox" / pxd / "channel_map.tsv"
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t")
        writer.writerow(["scheme row", "multiplex label", "channel", "deposited assignment", "source cell"])
        channel_row = 2 if pxd != "PXD030446" else 2
        start_col = 3 if pxd != "PXD030446" else 1
        end_col = 12 if pxd != "PXD030446" else 10
        for row in range(first, last + 1):
            multiplex = sheet.cell(row, 2).value if pxd != "PXD030446" else f"unlabelled row {row}"
            for col in range(start_col, end_col + 1):
                value = sheet.cell(row, col).value
                if value is None or value == "X":
                    continue
                channel = sheet.cell(channel_row, col).value
                writer.writerow([row, multiplex, f"TMT{str(channel).upper()}", value, sheet.cell(row, col).coordinate])


if __name__ == "__main__":
    for accession, args in SHEETS.items():
        extract(accession, *args)
