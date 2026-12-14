#!/bin/bash
# build with comma placeholder (sdrf-tools build splits 'files' on ','), then restore the real RAW names
set -e
export PATH=/home/thanadol/Documents/GitHub/sdrf-skills/.venv/bin:$PATH
P=PXD025439; D=scratchpad/$P
sdrf-tools build --samples $D/samples_placeholder.tsv --technical $D/technical.tsv --files $D/files_placeholder.json -t ms-proteomics@1.1.0 -o annotations/$P.sdrf.tsv
sed -i 's/__COMMA__/,/g' annotations/$P.sdrf.tsv
