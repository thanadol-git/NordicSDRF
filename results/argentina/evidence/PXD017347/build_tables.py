"""Build accession-checked source tables for the TMT portion of PXD017347."""

import csv
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
raws = [
    name for name in json.loads((HERE / "raw_names.json").read_text())
    if "_TMT_fr" in name
]
assert len(raws) == 3
additional_raws = [
    name for name in json.loads((HERE / "raw_names.json").read_text())
    if "_TMT_fr" not in name
]
assert additional_raws == ["Bert_181030_P0784_MR_CS_IP_1out10_R1.raw"]

channels = {
    "126": "TMT126",
    "127L": "TMT127N",
    "127H": "TMT127C",
    "128L": "TMT128N",
    "128H": "TMT128C",
    "129L": "TMT129N",
    "129H": "TMT129C",
    "130L": "TMT130N",
    "130H": "TMT130C",
}
fields = [
    "source name", "files", "label", "technical replicate",
    "characteristics[organism]", "characteristics[organism part]",
    "characteristics[biological replicate]", "characteristics[pooled sample]",
    "characteristics[developmental stage]", "characteristics[strain or breed]",
    "characteristics[sex]", "characteristics[disease]",
    "characteristics[immunoprecipitation condition]",
    "factor value[immunoprecipitation condition]",
]
rows = []
with (HERE / "metadata.csv").open(newline="") as handle:
    for datum in csv.DictReader(handle):
        code = datum["col.name"].removeprefix("signal_sum_")
        assert code in channels
        assert datum["file"] == "fractionated_merged_results_20181115_1056_proteins.txt"
        assert datum["rep"] in {"rep1", "rep2", "rep3"}
        condition = "mock" if datum["condition"] == "Mock" else "co-immunoprecipitation"
        assert datum["condition"] in {"Mock", "IP", "CE"}
        base_row = {
            "source name": datum["ID"],
            "files": ",".join(raws),
            "label": channels[code],
            "technical replicate": "1",
            "characteristics[organism]": "Rattus norvegicus",
            "characteristics[organism part]": "hippocampus",
            "characteristics[biological replicate]": datum["rep"].removeprefix("rep"),
            "characteristics[pooled sample]": "pooled",
            "characteristics[developmental stage]": "not available",
            "characteristics[strain or breed]": "Sprague-Dawley",
            "characteristics[sex]": "not available",
            "characteristics[disease]": "not available",
            "characteristics[immunoprecipitation condition]": condition,
            "factor value[immunoprecipitation condition]": condition,
        }
        rows.append(base_row)
        rows.append({**base_row, "files": additional_raws[0], "technical replicate": "2"})
assert len(rows) == 18
assert len({r["label"] for r in rows}) == 9
with (HERE / "samples.tsv").open("w", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)

(HERE / "tmt_raw_names.json").write_text(json.dumps(raws, indent=2) + "\n")
technical = [
    ("comment[sdrf version]", "v1.1.0"),
    ("comment[sdrf annotation tool]", "manual curation"),
    ("comment[proteomics data acquisition method]", "NT=Data-dependent acquisition;AC=PRIDE:0000627"),
    ("comment[instrument]", "NT=Q Exactive Plus;AC=MS:1002634"),
    ("comment[cleavage agent details]", "NT=Trypsin;AC=MS:1001251"),
    ("comment[dissociation method]", "NT=beam-type collision-induced dissociation;AC=MS:1000422"),
    ("comment[collision energy]", "32% NCE"),
    ("comment[precursor mass tolerance]", "10 ppm"),
    ("comment[fragment mass tolerance]", "0.02 Da"),
    ("comment[reduction reagent]", "NT=Dithiothreitol (DTT);AC=PRIDE:0000608"),
    ("comment[modification parameters]", "|".join([
        "NT=Carbamidomethyl;AC=UNIMOD:4;TA=C;MT=Fixed",
        "NT=TMT6plex;AC=UNIMOD:737;TA=K;MT=Fixed",
        "NT=Acetyl;AC=UNIMOD:1;PP=Protein N-term;MT=Variable",
        "NT=Oxidation;AC=UNIMOD:35;TA=M;MT=Variable",
        "NT=TMT6plex;AC=UNIMOD:737;PP=Any N-term;MT=Variable",
    ])),
]
with (HERE / "technical.tsv").open("w", newline="") as handle:
    writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
    writer.writerow(["column", "value"])
    writer.writerows(technical)
