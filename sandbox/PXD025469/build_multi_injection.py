"""Build PXD025469's deposited multi-injection WIFF SDRF from source tables.

The standard builder rejects more than one unlabelled source per file. Here the
Analyst Reporter PDFs document distinct injections in each shared WIFF.
"""
from pathlib import Path
import csv
import json
from tools.build import read_table, parse_samples, parse_technical, check_coordinates, expand, write_sdrf
from tools.contract import template_contract

root = Path(__file__).resolve().parents[2]
source = root / 'sandbox/PXD025469'
samples = parse_samples(*read_table(source / 'samples.tsv'))
technical = parse_technical(read_table(source / 'technical.tsv')[1])
files = set(json.loads((Path(__file__).parent / 'raw_files.json').read_text()))
with (source / 'injection_map.tsv').open(newline='') as f:
    mapped = {r['source name']: r['data file'] for r in csv.DictReader(f, delimiter='\t')}
assert len(samples) == len(mapped) == 15
assert len({s.source for s in samples}) == 15
assert len({s.assay for s in samples}) == 15
assert {f for s in samples for f in s.files} == files
for s in samples:
    assert len(s.files) == 1
    assert s.source in mapped and mapped[s.source] == s.files[0]
    assert s.assay and s.source in s.assay
check_coordinates(samples)
header, rows = expand(samples, technical, template_contract(['ms-proteomics', 'vertebrates']))
write_sdrf(header, rows, source / 'PXD025469.sdrf.tsv')
print(f'Wrote {len(rows)} rows, {len(header)} columns')
